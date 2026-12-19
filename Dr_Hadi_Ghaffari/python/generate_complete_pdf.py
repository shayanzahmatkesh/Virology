#!/usr/bin/env python3
"""
Medical Virology Portal — Complete Persian PDF Study Guide Generator (v2)
=========================================================================
Two-pass publication-grade Persian PDF textbook builder:
    exports/virology_complete_guide_fa.pdf

Features:
  - Full-bleed Forest-Green Cover Page with ZERO header and ZERO footer
  - Real Vazirmatn Persian typography in body, minimal header, and centered
    page-number-only footer (via Chromium CSS @page margin boxes)
  - Clickable Table of Contents with exact Persian page numbers for all 16 modules
  - Compact, balanced textbook flow (zero awkward empty whitespace gaps)
  - Separate Questions section (no spoilers!) followed by a compact Answer Key
    (does NOT repeat question stems) with exact clickable page references to
    the corresponding study-guide section!
"""

from __future__ import annotations

import html
import json
import re
import tempfile
from pathlib import Path
from typing import Any

import pymupdf
from playwright.sync_api import sync_playwright

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MOD_DIR = PROJECT_ROOT / "js" / "modules"
EXPORT_DIR = PROJECT_ROOT / "exports"
MINDMAP_EXPORT_DIR = EXPORT_DIR / "mindmaps"
OUTPUT_PDF = EXPORT_DIR / "virology_complete_guide_fa.pdf"

PERSIAN_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
OPTION_LETTERS = ["الف", "ب", "ج", "د", "هـ"]

LATEX_SYMBOLS = {
    r"\rightarrow": "→",
    r"\to": "→",
    r"\leftarrow": "←",
    r"\leftrightarrow": "↔",
    r"\ge": "≥",
    r"\geq": "≥",
    r"\le": "≤",
    r"\leq": "≤",
    r"\approx": "≈",
    r"\neq": "≠",
    r"\pm": "±",
    r"\times": "×",
    r"\cdot": "·",
    r"\alpha": "α",
    r"\beta": "β",
    r"\gamma": "γ",
    r"\delta": "δ",
    r"\Delta": "Δ",
    r"\mu": "μ",
    r"\sigma": "σ",
    r"\infty": "∞",
    r"\circ": "°",
}


def latex_expr_to_html(expr: str) -> str:
    """Convert inline/display LaTeX (MathJax/MathType) expressions to crisp HTML."""
    s = expr.strip()
    # Unwrap \mathrm{...}, \text{...}, \mathbf{...} iteratively (handles nested braces like \mathrm{PrP^{C}})
    for _ in range(4):
        s_new = re.sub(r"\\(?:mathrm|text|textrm|mathbf|mathit)\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", r"\1", s)
        if s_new == s:
            break
        s = s_new
    # \frac{a}{b}
    s = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", r"<span class='m-frac'><span>\1</span><span>\2</span></span>", s)
    # Named symbols
    for k, v in LATEX_SYMBOLS.items():
        s = s.replace(k, v)
    # Superscripts & subscripts (braced then single-char)
    s = re.sub(r"\^\{([^{}]+)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"_\{([^{}]+)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([A-Za-z0-9+\-−])", r"<sup>\1</sup>", s)
    s = re.sub(r"_([A-Za-z0-9+\-−])", r"<sub>\1</sub>", s)
    s = s.replace("{", "").replace("}", "")
    return f'<span class="math-expr" dir="ltr">{s}</span>'


def render_latex_math(html_text: str) -> str:
    """Replace all $$...$$, $...$, \\(...\\), and \\[...\\] formulas with clean HTML math."""
    if not html_text:
        return html_text
    out = re.sub(r"\$\$([^$]+?)\$\$", lambda m: f'<div class="math-display" dir="ltr">{latex_expr_to_html(m.group(1))}</div>', html_text)
    out = re.sub(r"\\\[(.+?)\\\]", lambda m: f'<div class="math-display" dir="ltr">{latex_expr_to_html(m.group(1))}</div>', out, flags=re.S)
    out = re.sub(r"\\\((.+?)\\\)", lambda m: latex_expr_to_html(m.group(1)), out, flags=re.S)
    out = re.sub(r"\$([^$\n]+?)\$", lambda m: latex_expr_to_html(m.group(1)), out)
    return out


def fa_num(n: int | str) -> str:
    return str(n).translate(PERSIAN_DIGITS)


def load_all_modules() -> list[dict[str, Any]]:
    modules = []
    for idx in range(1, 17):
        p = MOD_DIR / f"mod{idx:02d}.js"
        txt = p.read_text(encoding="utf-8")
        data = json.loads(txt[txt.find("{") : txt.rfind("}") + 1])
        data["_fileKey"] = f"mod{idx:02d}"
        data["_order"] = idx
        modules.append(data)
    return modules


def select_essential_figures(figures: list[dict[str, Any]], max_per_section: int = 2) -> list[dict[str, Any]]:
    """Select verified local scientific figures (SVGs prioritized, then key lecture PNGs)."""
    local_svgs = []
    local_imgs = []
    for fig in figures or []:
        src = (fig.get("src") or "").strip()
        if not src or src.startswith(("http://", "https://")):
            continue
        fp = PROJECT_ROOT / src.replace("/", "\\")
        if not fp.exists():
            continue
        item = dict(fig)
        item["_uri"] = fp.as_uri()
        if src.lower().endswith(".svg"):
            local_svgs.append(item)
        else:
            local_imgs.append(item)

    chosen = local_svgs[:max_per_section]
    remaining = max_per_section - len(chosen)
    if remaining > 0:
        chosen.extend(local_imgs[:remaining])
    return chosen


def render_summary_html(mod: dict[str, Any]) -> str:
    cards = mod.get("summary") or []
    if not cards:
        return ""
    blocks = []
    for card in cards:
        title = html.escape(card.get("titleFa") or "")
        pts = card.get("points") or card.get("bullets") or []
        lis = "".join(
            f"<li>{p.get('fa', '')}</li>" for p in pts if isinstance(p, dict) and p.get("fa")
        )
        tbl_html = ""
        if card.get("table"):
            t = card["table"]
            ths = "".join(f"<th>{h.get('fa', '')}</th>" for h in t.get("headers", []))
            trs = "".join(
                "<tr>" + "".join(f"<td>{c.get('fa', '')}</td>" for c in row) + "</tr>"
                for row in t.get("rows", [])
            )
            tbl_html = f'<table class="pdf-table"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>'
        blocks.append(f"""
        <div class="sum-card">
          <h4>{title}</h4>
          {"<ul>" + lis + "</ul>" if lis else ""}
          {tbl_html}
        </div>""")

    stitle = html.escape(mod.get("summaryTitleFa") or f"خلاصهٔ شب‌امتحانی مبحث {fa_num(mod['_order'])}")
    return f"""
    <section class="special-block summary-block">
      <div class="special-head">
        <span class="pill-badge">مرور شب‌امتحانی</span>
        <h3>⚡ {stitle}</h3>
      </div>
      <div class="sum-grid">{"".join(blocks)}</div>
    </section>"""


def render_quiz_and_key_html(
    mod: dict[str, Any],
    sec_meta: dict[str, tuple[str, str]],
    page_map: dict[str, int],
) -> str:
    """
    Part 1: Clean Questions ONLY (no answer highlighted, no rationale -> true self-test).
    Part 2: Compact Answer Key (does NOT repeat question stems) with clickable
            exact page reference to the matching study-guide section!
    """
    qs = mod.get("quiz") or []
    if not qs:
        return ""

    order = mod["_order"]
    q_cards = []
    key_cards = []

    for qi, item in enumerate(qs, 1):
        src = item.get("source", "authored")
        badge = '<span class="q-badge is-prof">استاد</span>' if src == "prof" else '<span class="q-badge is-auth">تألیفی</span>'
        stem = item.get("stemFa") or ""
        correct_idx = item.get("correctIndex", 0)
        correct_letter = OPTION_LETTERS[correct_idx] if 0 <= correct_idx < len(OPTION_LETTERS) else fa_num(correct_idx + 1)

        opts_html = []
        for oi, opt in enumerate(item.get("options") or []):
            letter = OPTION_LETTERS[oi] if oi < len(OPTION_LETTERS) else fa_num(oi + 1)
            opts_html.append(f'<div class="q-opt"><strong>{letter})</strong> {opt.get("fa", "")}</div>')

        q_cards.append(f"""
        <div class="q-card">
          <div class="q-stem"><span class="q-num">{fa_num(qi)}.</span> {stem} {badge}</div>
          <div class="q-opts">{"".join(opts_html)}</div>
        </div>""")

        # Answer Key entry (compact, no repeated stem, clickable page ref)
        sec_id = item.get("sectionId") or ""
        anchor = f"sec-{sec_id}"
        sec_num, sec_title = sec_meta.get(sec_id, (f"{fa_num(order)}", f"مبحث {fa_num(order)}"))
        pg = page_map.get(anchor) or page_map.get(f"mod-{order}")
        pg_label = f"صفحهٔ {fa_num(pg)}" if pg else "صفحهٔ —"
        short_sec = sec_title if len(sec_title) <= 38 else (sec_title[:36] + "…")
        rat = item.get("rationaleFa") or ""

        key_cards.append(f"""
        <div class="key-item">
          <div class="key-top">
            <span class="key-qnum">سؤال {fa_num(qi)}</span>
            <span class="key-ans">گزینهٔ {correct_letter}</span>
            <a href="#{anchor}" class="key-ref">📖 {pg_label} • بخش {sec_num}: {html.escape(short_sec)}</a>
          </div>
          <div class="key-rat">{rat}</div>
        </div>""")

    return f"""
    <section class="special-block quiz-block">
      <div class="special-head">
        <span class="pill-badge is-amber">آزمون خودارزیابی</span>
        <h3>📝 نمونه سؤالات مبحث {fa_num(order)} ({fa_num(len(qs))} سؤال)</h3>
      </div>
      <div class="q-list">{"".join(q_cards)}</div>
    </section>

    <section class="special-block key-block">
      <div class="special-head is-key">
        <span class="pill-badge">پاسخنامه</span>
        <h3>✅ کلید و پاسخنامهٔ تشریحی مبحث {fa_num(order)}</h3>
      </div>
      <div class="key-list">{"".join(key_cards)}</div>
    </section>"""


def build_complete_html(modules: list[dict[str, Any]], page_map: dict[str, int]) -> str:
    total_sec = sum(len(m.get("sections", [])) for m in modules)
    total_q = sum(len(m.get("quiz", [])) for m in modules)

    # Table of Contents with exact clickable page numbers
    toc_rows = []
    for m in modules:
        order = m["_order"]
        anchor = f"mod-{order}"
        title = html.escape(m.get("titleFa", ""))
        sec_names = " • ".join(html.escape(s.get("titleFa", "")) for s in m.get("sections", []))
        q_cnt = len(m.get("quiz", []))
        pg = page_map.get(anchor)
        pg_badge = f"صفحهٔ {fa_num(pg)}" if pg else "صفحهٔ —"
        toc_rows.append(f"""
        <a href="#{anchor}" class="toc-item">
          <div class="toc-top">
            <span class="toc-num">مبحث {fa_num(order)}</span>
            <strong class="toc-title">{title}</strong>
            <span class="toc-meta">{fa_num(len(m.get("sections", [])))} بخش • {fa_num(q_cnt)} تست</span>
            <span class="toc-page-num">{pg_badge}</span>
          </div>
          <div class="toc-subs">{sec_names}</div>
        </a>""")

    # All 16 Modules Content
    mod_sections_html = []
    for m in modules:
        order = m["_order"]
        fkey = m["_fileKey"]
        title = html.escape(m.get("titleFa", ""))
        desc = html.escape(m.get("shortDescFa", ""))
        mm_png = MINDMAP_EXPORT_DIR / fkey / f"{fkey}_mindmap.png"
        mm_block = ""
        if mm_png.exists():
            mm_block = f"""
            <div class="mm-box">
              <div class="mm-box-head">🧠 مایندمپ جامع مبحث {fa_num(order)}</div>
              <img src="{mm_png.as_uri()}" alt="مایندمپ مبحث {order}" class="mm-img"/>
            </div>"""

        sec_meta: dict[str, tuple[str, str]] = {}
        secs_html = []
        for si, s in enumerate(m.get("sections", []), 1):
            sid = s.get("id") or f"m{order}-s{si}"
            snum = f"{fa_num(order)}.{fa_num(si)}"
            stitle_raw = s.get("titleFa", "")
            sec_meta[sid] = (snum, stitle_raw)
            stitle = html.escape(stitle_raw)
            body_html = s.get("html") or ""
            figs = select_essential_figures(s.get("figures") or [], max_per_section=2)
            figs_html = ""
            if figs:
                fig_cards = []
                for f in figs:
                    tag = html.escape(f.get("tagFa") or f.get("tagEn") or "شکل علمی")
                    cap = html.escape(f.get("captionFa") or "")
                    fig_cards.append(f"""
                    <figure class="pdf-fig">
                      <img src="{f['_uri']}" alt="{tag}"/>
                      <figcaption><strong>{tag}</strong>{(" — " + cap) if cap else ""}</figcaption>
                    </figure>""")
                grid_cls = "fig-grid two-col" if len(fig_cards) == 2 else "fig-grid one-col"
                figs_html = f'<div class="{grid_cls}">{"".join(fig_cards)}</div>'

            secs_html.append(f"""
            <article class="sec-article" id="sec-{sid}">
              <div class="sec-head">
                <span class="sec-num">{snum}</span>
                <h3>{stitle}</h3>
              </div>
              <div class="sec-body">{body_html}</div>
              {figs_html}
            </article>""")

        mod_sections_html.append(f"""
        <div class="module-wrap" id="mod-{order}">
          <header class="mod-banner">
            <div class="mod-banner-top">
              <span class="mod-badge">مبحث {fa_num(order)} از ۱۶</span>
              <span class="mod-counts">{fa_num(len(m.get("sections", [])))} بخش • {fa_num(len(m.get("quiz", [])))} سؤال چهارگزینه‌ای</span>
            </div>
            <h2>{title}</h2>
            <p>{desc}</p>
          </header>
          {mm_block}
          {"".join(secs_html)}
          {render_summary_html(m)}
          {render_quiz_and_key_html(m, sec_meta, page_map)}
        </div>""")

    return f"""<!DOCTYPE html>
<html lang="fa" dir="rtl" data-lang-mode="fa">
<head>
<meta charset="utf-8">
<title>جزوه جامع ویروس‌شناسی پزشکی</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800;900&amp;display=swap" rel="stylesheet">
<style>
  /* ==================== PAGE & MARGIN BOXES (Vazirmatn!) ==================== */
  @page {{
    size: A4 portrait;
    margin: 20mm 12.5mm 16mm 12.5mm;
    @top-center {{
      content: "ویروس‌شناسی پزشکی • دکتر هادی غفاری";
      font-family: "Vazirmatn", "Segoe UI", Tahoma, sans-serif;
      font-size: 8.2pt;
      font-weight: 700;
      color: #3d634a;
      vertical-align: bottom;
      padding-top: 6mm;
      padding-bottom: 2.2mm;
      margin-bottom: 3.5mm;
      border-bottom: 0.75pt solid #cfe0d2;
      width: 100%;
    }}
    @bottom-center {{
      content: counter(page, persian);
      font-family: "Vazirmatn", "Segoe UI", Tahoma, sans-serif;
      font-size: 8.6pt;
      font-weight: 800;
      color: #2f6b46;
      vertical-align: top;
      padding-top: 3mm;
    }}
  }}

  /* ZERO header and ZERO footer on the Cover Page */
  @page cover {{
    size: A4 portrait;
    margin: 0;
    @top-center {{ content: none; border: none; }}
    @bottom-center {{ content: none; border: none; }}
  }}

  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0;
    font-family: "Vazirmatn", "Segoe UI", Tahoma, Arial, sans-serif;
    color: #1c2a20;
    background: #ffffff;
    font-size: 9.2pt;
    line-height: 1.66;
    direction: rtl;
  }}

  .lang-en, .en-only, [lang="en"] {{ display: none !important; }}
  .lang-fa {{ display: inline; }}

  /* Crisp LTR isolation for Math formulas inside RTL Persian text */
  .math-expr, .mt-formula, .auto-math, .chem {{
    direction: ltr;
    unicode-bidi: isolate;
    display: inline-block;
    font-family: "Cambria Math", "Segoe UI", Georgia, serif;
    font-weight: 600;
    color: #163622;
    padding: 0 0.8px;
  }}
  .math-expr sup, .math-expr sub {{
    font-size: 72%;
    line-height: 0;
  }}
  .math-display {{
    display: block;
    margin: 2.2mm auto;
    text-align: center;
  }}
  .m-frac {{
    display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; font-size: 85%;
  }}
  .m-frac > span:first-child {{ border-bottom: 1px solid currentColor; padding: 0 2px; }}

  /* ==================== COVER PAGE ==================== */
  .cover-page {{
    page: cover;
    width: 210mm;
    height: 297mm;
    page-break-after: always;
    position: relative;
    background: linear-gradient(155deg, #163a24 0%, #245939 50%, #174640 100%);
    color: #ffffff;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 22mm 18mm 20mm;
    overflow: hidden;
  }}
  .cover-decor-1 {{
    position: absolute; top: -35mm; left: -35mm;
    width: 118mm; height: 118mm; border-radius: 50%;
    background: rgba(255, 255, 255, 0.05);
  }}
  .cover-decor-2 {{
    position: absolute; bottom: -48mm; right: -25mm;
    width: 145mm; height: 145mm; border-radius: 50%;
    background: rgba(139, 214, 167, 0.07);
  }}
  .cover-top {{
    position: relative; z-index: 2;
    border-bottom: 1px solid rgba(255,255,255,0.22);
    padding-bottom: 7mm;
    display: flex; justify-content: space-between; align-items: center;
  }}
  .cover-uni {{ font-size: 10.8pt; font-weight: 700; color: #d8f1df; }}
  .cover-tag {{
    background: rgba(255,255,255,0.16);
    padding: 1.8mm 5mm; border-radius: 99px;
    font-size: 8.8pt; font-weight: 700;
  }}
  .cover-center {{
    position: relative; z-index: 2;
    text-align: center;
    padding: 10mm 6mm;
  }}
  .cover-emblem {{
    width: 24mm; height: 24mm; margin: 0 auto 8mm;
    border-radius: 6mm;
    background: rgba(255,255,255,0.14);
    border: 1.5px solid rgba(255,255,255,0.3);
    display: flex; align-items: center; justify-content: center;
    font-size: 28pt;
  }}
  .cover-title {{
    margin: 0 0 5mm;
    font-size: 30pt; font-weight: 900; line-height: 1.35;
  }}
  .cover-sub {{
    margin: 0 auto 10mm;
    max-width: 148mm;
    font-size: 11.5pt; font-weight: 500; line-height: 1.8;
    color: #e3f4e8;
  }}
  .cover-stats {{
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 4mm; margin-top: 8mm;
  }}
  .cstat {{
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.22);
    border-radius: 4mm;
    padding: 4.5mm 3mm;
  }}
  .cstat strong {{ display: block; font-size: 16pt; font-weight: 900; color: #ffffff; }}
  .cstat span {{ font-size: 8.4pt; color: #d5eedc; }}

  .cover-bottom {{
    position: relative; z-index: 2;
    background: rgba(0,0,0,0.18);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 5mm;
    padding: 6mm 8mm;
    display: flex; justify-content: space-between; align-items: center;
    font-size: 10pt;
  }}

  /* ==================== TABLE OF CONTENTS ==================== */
  .toc-page {{
    page-break-after: always;
  }}
  .toc-banner {{
    background: linear-gradient(135deg, #2f6b46, #1d6b60);
    color: #ffffff;
    padding: 4.5mm 6.5mm;
    border-radius: 3.8mm;
    margin-bottom: 4mm;
  }}
  .toc-banner h2 {{ margin: 0; font-size: 14pt; font-weight: 900; }}
  .toc-banner p {{ margin: 0.8mm 0 0; font-size: 8.3pt; opacity: 0.92; }}
  .toc-item {{
    display: block;
    text-decoration: none;
    color: inherit;
    border: 1px solid #d5e3d7;
    border-right: 3.5px solid #2f6b46;
    border-radius: 2.2mm;
    padding: 1.9mm 3.2mm;
    margin-bottom: 1.7mm;
    background: #fbfdfb;
    break-inside: avoid;
  }}
  .toc-top {{
    display: flex; align-items: center; gap: 2.2mm; flex-wrap: nowrap;
  }}
  .toc-num {{
    background: #2f6b46; color: #fff;
    padding: 0.3mm 2mm; border-radius: 99px;
    font-size: 7.3pt; font-weight: 800; white-space: nowrap;
  }}
  .toc-title {{ font-size: 8.9pt; color: #183021; flex: 1; }}
  .toc-meta {{ font-size: 7.2pt; color: #546e5c; font-weight: 600; white-space: nowrap; }}
  .toc-page-num {{
    background: #e6f2e9; color: #1e5232;
    border: 1px solid #bdd6c3;
    padding: 0.3mm 2.2mm; border-radius: 99px;
    font-size: 7.5pt; font-weight: 800; white-space: nowrap;
  }}
  .toc-subs {{ font-size: 7.1pt; color: #5f7365; margin-top: 0.8mm; line-height: 1.45; }}

  /* ==================== MODULE BANNER & MINDMAP ==================== */
  .module-wrap {{
    page-break-before: always;
  }}
  .mod-banner {{
    background: linear-gradient(135deg, #245738 0%, #2f6b46 58%, #1d6b60 100%);
    color: #ffffff;
    border-radius: 4mm;
    padding: 4.5mm 6mm;
    margin-bottom: 3.8mm;
    break-inside: avoid;
  }}
  .mod-banner-top {{
    display: flex; justify-content: space-between; align-items: center;
    margin-bottom: 1.4mm;
  }}
  .mod-badge {{
    background: rgba(255,255,255,0.22);
    padding: 0.6mm 3mm; border-radius: 99px;
    font-size: 8.2pt; font-weight: 800;
  }}
  .mod-counts {{ font-size: 7.8pt; opacity: 0.92; font-weight: 600; }}
  .mod-banner h2 {{ margin: 0 0 1.4mm; font-size: 13.5pt; font-weight: 900; line-height: 1.38; }}
  .mod-banner p {{ margin: 0; font-size: 8.4pt; line-height: 1.55; opacity: 0.94; }}

  .mm-box {{
    border: 1.2px solid #bfd5c3;
    border-radius: 3mm;
    overflow: hidden;
    margin-bottom: 4mm;
    background: #ffffff;
    break-inside: avoid;
  }}
  .mm-box-head {{
    background: #e9f3eb;
    color: #214e33;
    font-size: 8.4pt; font-weight: 800;
    padding: 1.4mm 3mm;
    border-bottom: 1px solid #cfe0d2;
  }}
  .mm-img {{
    display: block;
    width: 100%;
    height: auto;
    max-height: 92mm;
    object-fit: contain;
    background: #f8fbf8;
  }}

  /* ==================== SECTION CONTENT (COMPACT FLOW) ==================== */
  .sec-article {{
    margin-bottom: 4mm;
    padding-bottom: 2.5mm;
    border-bottom: 1px dashed #d3e2d5;
  }}
  .sec-head {{
    display: flex; align-items: center; gap: 2.2mm;
    margin-bottom: 2mm;
    padding: 1.4mm 2.8mm;
    background: #eff6f0;
    border-right: 3.5px solid #2f6b46;
    border-radius: 1.8mm;
    break-after: avoid;
  }}
  .sec-num {{
    background: #2f6b46; color: #ffffff;
    font-size: 7.6pt; font-weight: 800;
    padding: 0.35mm 1.8mm; border-radius: 1.4mm;
  }}
  .sec-head h3 {{ margin: 0; font-size: 10.2pt; font-weight: 800; color: #193222; }}

  .sec-article p {{ margin: 0 0 1.8mm; text-align: justify; orphans: 3; widows: 3; }}
  .sec-article h2, .sec-article h3:not(.sec-head h3), .sec-article h4, .sec-article h5, .sec-article h6 {{
    margin: 2.8mm 0 1.2mm; font-size: 9.6pt; font-weight: 800; color: #245738;
    break-after: avoid; page-break-after: avoid;
    break-inside: avoid; page-break-inside: avoid;
  }}
  .keep-together {{
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  .sec-article ul, .sec-article ol {{ margin: 0 0 2mm; padding-right: 5mm; }}
  .sec-article li {{ margin-bottom: 0.7mm; orphans: 2; widows: 2; }}

  .callout, .note-box, .clinical-box, .exam-box, .pearl-box, .warn-box {{
    background: #f2f8f3;
    border: 1px solid #c9decb;
    border-right: 3.5px solid #2f6b46;
    border-radius: 2.2mm;
    padding: 2mm 3mm;
    margin: 2mm 0;
    break-inside: avoid;
  }}
  .callout-title {{ font-weight: 800; color: #225437; margin-bottom: 0.8mm; }}

  /* Unified styling for ALL tables across the entire PDF (all 71+ atlas-tables & summary tables) */
  .atlas-table-wrap, .atlas-table-scroll {{
    width: 100%;
    overflow: visible;
    margin: 2mm 0 2.8mm;
  }}
  table, .atlas-table, .pdf-table {{
    width: 100%;
    border-collapse: collapse;
    margin: 2mm 0 2.6mm;
    font-size: 8.1pt;
    line-height: 1.52;
    break-inside: auto;
  }}
  .atlas-table-wrap table, .atlas-table-scroll table {{
    margin: 0;
  }}
  thead {{ display: table-header-group; }}
  table th, .atlas-table th, .pdf-table th {{
    background: #2f6b46 !important;
    color: #ffffff !important;
    font-weight: 800;
    text-align: right;
    padding: 1.5mm 2.2mm;
    border: 1px solid #245436;
  }}
  table td, .atlas-table td, .pdf-table td {{
    padding: 1.4mm 2.2mm;
    border: 1px solid #c8dbc9;
    vertical-align: top;
    text-align: right;
  }}
  table tbody tr:nth-child(even) td, .atlas-table tbody tr:nth-child(even) td, .pdf-table tbody tr:nth-child(even) td {{
    background: #f5faf6;
  }}
  table tbody tr:nth-child(odd) td, .atlas-table tbody tr:nth-child(odd) td, .pdf-table tbody tr:nth-child(odd) td {{
    background: #ffffff;
  }}
  table tr {{ break-inside: avoid; page-break-inside: avoid; }}

  /* Compact, crisp figures so pages never get awkward half-empty gaps */
  .fig-grid {{
    display: grid; gap: 2.5mm; margin: 2.2mm 0 1mm;
  }}
  .fig-grid.one-col {{ grid-template-columns: 1fr; }}
  .fig-grid.two-col {{ grid-template-columns: 1fr 1fr; }}
  .pdf-fig {{
    margin: 0;
    border: 1px solid #cfe0d2;
    border-radius: 2.4mm;
    padding: 1.6mm;
    background: #fbfdfb;
    text-align: center;
    break-inside: avoid;
  }}
  .pdf-fig img {{
    max-width: 100%;
    max-height: 48mm;
    width: auto;
    height: auto;
    object-fit: contain;
    display: block;
    margin: 0 auto 1.2mm;
  }}
  .fig-grid.one-col .pdf-fig img {{ max-height: 58mm; }}
  .pdf-fig figcaption {{
    font-size: 7.3pt; color: #405446; line-height: 1.42; text-align: right;
  }}

  /* ==================== SUMMARY ==================== */
  .special-block {{ margin-top: 4mm; padding-top: 2mm; }}
  .special-head {{
    display: flex; align-items: center; gap: 2.2mm;
    margin-bottom: 2.5mm; padding-bottom: 1.2mm;
    border-bottom: 1.8px solid #2f6b46;
    break-after: avoid;
  }}
  .special-head.is-key {{ border-bottom-color: #1d6b60; }}
  .special-head h3 {{ margin: 0; font-size: 10.6pt; font-weight: 900; color: #1b3826; }}
  .pill-badge {{
    background: #1d6b60; color: #fff;
    padding: 0.45mm 2.4mm; border-radius: 99px;
    font-size: 7.2pt; font-weight: 800;
  }}
  .pill-badge.is-amber {{ background: #8a6d1b; }}

  .sum-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 2.4mm; }}
  .sum-card {{
    background: #f4faf5;
    border: 1px solid #c5dcc9;
    border-top: 2.5px solid #1d6b60;
    border-radius: 2.4mm;
    padding: 2mm 2.8mm;
    break-inside: avoid;
  }}
  .sum-card h4 {{ margin: 0 0 1.2mm; font-size: 8.6pt; font-weight: 800; color: #1d574d; }}
  .sum-card ul {{ margin: 0; padding-right: 4mm; font-size: 7.9pt; line-height: 1.5; }}
  .sum-card li {{ margin-bottom: 0.6mm; }}

  /* ==================== QUESTIONS (CLEAN, NO SPOILERS!) ==================== */
  .q-list {{ display: flex; flex-direction: column; gap: 2mm; }}
  .q-card {{
    border: 1px solid #d4e2d6;
    border-radius: 2.4mm;
    padding: 2mm 2.8mm;
    background: #ffffff;
    break-inside: avoid;
  }}
  .q-num {{ font-weight: 900; color: #2f6b46; margin-left: 1mm; }}
  .q-badge {{
    font-size: 6.7pt; font-weight: 800; padding: 0.2mm 1.8mm;
    border-radius: 99px; margin-right: 1.5mm; vertical-align: middle;
  }}
  .q-badge.is-prof {{ background: #e1f2e6; color: #1f5c37; }}
  .q-badge.is-auth {{ background: #f4eee0; color: #7a5c14; }}
  .q-stem {{ font-size: 8.7pt; font-weight: 700; color: #16261b; margin-bottom: 1.4mm; }}
  .q-opts {{
    display: grid; grid-template-columns: 1fr 1fr; gap: 1mm 2.5mm;
    font-size: 8pt;
  }}
  .q-opt {{
    padding: 0.8mm 1.8mm; border-radius: 1.4mm;
    background: #f8fbf8; border: 1px solid #e3ece4;
  }}

  /* ==================== SEPARATE ANSWER KEY (NO REPEATED STEMS!) ==================== */
  .key-block {{ margin-top: 4.5mm; }}
  .key-list {{ display: flex; flex-direction: column; gap: 1.8mm; }}
  .key-item {{
    border: 1px solid #cfe0d2;
    border-right: 3.5px solid #2f6b46;
    border-radius: 2.2mm;
    padding: 1.8mm 2.8mm;
    background: #f7fbf8;
    break-inside: avoid;
  }}
  .key-top {{
    display: flex; align-items: center; gap: 2mm; flex-wrap: wrap;
    margin-bottom: 1mm;
  }}
  .key-qnum {{ font-size: 8.2pt; font-weight: 900; color: #1c3d28; }}
  .key-ans {{
    background: #2f6b46; color: #ffffff;
    padding: 0.25mm 2.2mm; border-radius: 99px;
    font-size: 7.4pt; font-weight: 800;
  }}
  .key-ref {{
    text-decoration: none;
    background: #e6f2e9; color: #1e5232;
    border: 1px solid #bdd6c3;
    padding: 0.25mm 2.2mm; border-radius: 99px;
    font-size: 7.2pt; font-weight: 700;
    margin-right: auto;
  }}
  .key-rat {{ font-size: 8pt; color: #2b3f31; line-height: 1.55; }}
</style>
</head>
<body>

  <!-- COVER PAGE (ZERO HEADER, ZERO FOOTER) -->
  <section class="cover-page">
    <div class="cover-decor-1"></div>
    <div class="cover-decor-2"></div>
    <div class="cover-top">
      <div class="cover-uni">دانشگاه علوم پزشکی سمنان • دانشکدهٔ پزشکی • گروه میکروب‌شناسی</div>
      <div class="cover-tag">نسخهٔ کامل آموزشی</div>
    </div>
    <div class="cover-center">
      <div class="cover-emblem">🦠</div>
      <h1 class="cover-title">جزوهٔ جامع ویروس‌شناسی پزشکی</h1>
      <p class="cover-sub">
        مجموعهٔ کامل و یکپارچهٔ تمام ۱۶ مبحث ویروس‌شناسی پزشکی؛ شامل متن کامل درسنامه، مایندمپ اختصاصی هر مبحث، شکل‌های علمی کلیدی، خلاصه‌های شب‌امتحانی و بانک کامل سؤالات همراه با پاسخنامهٔ تشریحی ارجاع‌دار
      </p>
      <div class="cover-stats">
        <div class="cstat"><strong>۱۶</strong><span>مبحث کامل</span></div>
        <div class="cstat"><strong>{fa_num(total_sec)}</strong><span>فصل آموزشی</span></div>
        <div class="cstat"><strong>۱۶</strong><span>مایندمپ اختصاصی</span></div>
        <div class="cstat"><strong>{fa_num(total_q)}</strong><span>سؤال + پاسخنامه</span></div>
      </div>
    </div>
    <div class="cover-bottom">
      <div><strong>استاد درس:</strong> دکتر هادی غفاری</div>
      <div><strong>نویسندگان و تدوین:</strong> شایان زحمت‌کش، ستایش جاویدپور</div>
    </div>
  </section>

  <!-- TABLE OF CONTENTS -->
  <section class="toc-page">
    <div class="toc-banner">
      <h2>📚 فهرست مطالب جزوهٔ جامع ویروس‌شناسی پزشکی</h2>
      <p>برای رفتن مستقیم به هر مبحث روی عنوان یا شمارهٔ صفحه کلیک کنید</p>
    </div>
    {"".join(toc_rows)}
  </section>

  <!-- ALL 16 MODULES -->
  {"".join(mod_sections_html)}

</body>
</html>
"""


def launch_browser(p):
    for kwargs in (
        {"headless": True},
        {"channel": "msedge", "headless": True},
        {"channel": "chrome", "headless": True},
    ):
        try:
            return p.chromium.launch(**kwargs)
        except Exception:
            continue
    raise RuntimeError("Could not launch Chromium, Edge, or Chrome via Playwright.")


def render_pdf_from_html(browser, html_str: str, out_pdf: Path) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".html", encoding="utf-8", delete=False) as tf:
        tf.write(html_str)
        tmp_html = Path(tf.name)
    try:
        page = browser.new_page()
        page.goto(tmp_html.as_uri(), wait_until="networkidle")
        page.evaluate("document.fonts ? document.fonts.ready : Promise.resolve()")
        # Prevent orphaned headings at bottom of pages by grouping each heading
        # with its immediately following content block when reasonably sized.
        page.evaluate("""() => {
          const heads = Array.from(document.querySelectorAll('.sec-body h2, .sec-body h3, .sec-body h4, .sec-body h5, .sec-body h6'));
          for (const h of heads) {
            const next = h.nextElementSibling;
            if (!next || h.parentElement.classList.contains('keep-together')) continue;
            const hRect = h.getBoundingClientRect();
            const nRect = next.getBoundingClientRect();
            if ((hRect.height + nRect.height) < 280) {
              const wrap = document.createElement('div');
              wrap.className = 'keep-together';
              h.parentNode.insertBefore(wrap, h);
              wrap.appendChild(h);
              wrap.appendChild(next);
            }
          }
          // Also keep .sec-head with the first child of .sec-body if short
          const secHeads = Array.from(document.querySelectorAll('.sec-article > .sec-head'));
          for (const sh of secHeads) {
            const body = sh.nextElementSibling;
            if (!body || !body.classList.contains('sec-body') || !body.firstElementChild) continue;
            const first = body.firstElementChild;
            if (first.matches('table, .atlas-table-wrap, .atlas-table-scroll') || first.querySelector('table')) continue;
            if ((sh.getBoundingClientRect().height + first.getBoundingClientRect().height) < 260) {
              const wrap = document.createElement('div');
              wrap.className = 'keep-together';
              sh.parentNode.insertBefore(wrap, sh);
              wrap.appendChild(sh);
              wrap.appendChild(first);
            }
          }
        }""")
        page.wait_for_timeout(250)
        page.pdf(
            path=str(out_pdf),
            format="A4",
            landscape=False,
            print_background=True,
            prefer_css_page_size=True,
            display_header_footer=False,
        )
        page.close()
    finally:
        tmp_html.unlink(missing_ok=True)


def extract_named_dest_pages(pdf_path: Path) -> dict[str, int]:
    """Read exact 1-based page numbers for every named destination (#mod-X, #sec-ID)."""
    doc = pymupdf.open(str(pdf_path))
    names = doc.resolve_names()
    page_map: dict[str, int] = {}
    for dest_name, info in names.items():
        if isinstance(info, dict) and "page" in info and info["page"] >= 0:
            page_map[dest_name] = info["page"] + 1
    doc.close()
    return page_map


def main() -> None:
    modules = load_all_modules()
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = launch_browser(p)

        # PASS 1: Render draft PDF to compute exact page numbers for every module & section
        pass1_pdf = EXPORT_DIR / "_tmp_pass1.pdf"
        html_p1 = render_latex_math(build_complete_html(modules, page_map={}))
        render_pdf_from_html(browser, html_p1, pass1_pdf)
        page_map = extract_named_dest_pages(pass1_pdf)
        print(f"[Pass 1] Extracted {len(page_map)} exact anchor page numbers.")

        # PASS 2: Render final PDF with exact TOC page numbers & Answer Key section page refs
        html_p2 = render_latex_math(build_complete_html(modules, page_map=page_map))
        render_pdf_from_html(browser, html_p2, OUTPUT_PDF)
        pass1_pdf.unlink(missing_ok=True)
        browser.close()

    doc = pymupdf.open(str(OUTPUT_PDF))
    total_pages = len(doc)
    doc.close()
    size_mb = OUTPUT_PDF.stat().st_size / (1024 * 1024)
    print(f"[OK] Final PDF generated: {OUTPUT_PDF} ({total_pages} pages, {size_mb:.2f} MB)")


if __name__ == "__main__":
    main()
