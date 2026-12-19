#!/usr/bin/env python3
"""
Medical Virology Portal — Mindmap Export Engine (PNG, PDF & Word — A4 Landscape)
================================================================================
Generates publication-grade mindmaps for all 16 sessions:
  - PNG  : High-resolution (2x DPI, ~2245x1587px) visual mindmap
  - PDF  : Exact A4 Landscape (297mm x 210mm) vector/crisp typography via Chromium
  - DOCX : Exact A4 Landscape (29.7cm x 21.0cm) Microsoft Word document containing
           the high-res mindmap image on Page 1 + an editable structured RTL
           study outline on Page 2.

Usage:
    python python/generate_mindmaps.py              # Generate all 16 sessions
    python python/generate_mindmaps.py mod3 mod14   # Generate specific sessions
"""

from __future__ import annotations

import html
import json
import re
import sys
import tempfile
from pathlib import Path
from typing import Any

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor
from playwright.sync_api import sync_playwright

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MINDMAP_JS = PROJECT_ROOT / "js" / "mindmap-data.js"
EXPORT_ROOT = PROJECT_ROOT / "exports" / "mindmaps"


def load_mindmap_data() -> dict[str, Any]:
    """Parse window.VIRO_MINDMAPS from js/mindmap-data.js into a Python dict."""
    raw = MINDMAP_JS.read_text(encoding="utf-8")
    start = raw.find("{")
    end = raw.rfind("}")
    js_obj = raw[start : end + 1]
    # Convert JS object literal keys to strict JSON
    json_str = re.sub(r'([{,]\s*)([A-Za-z_][A-Za-z0-9_]*)(\s*:)', r'\1"\2"\3', js_obj)
    return json.loads(json_str)


def build_a4_html(mod: dict[str, Any], lang: str = "fa") -> str:
    """Build a self-contained A4 Landscape HTML document with SVG Bezier mindmap."""
    branches = mod.get("branches", [])
    mid = (len(branches) + 1) // 2
    right_branches = branches[:mid]
    left_branches = branches[mid:]

    def render_branch(b: dict[str, Any]) -> str:
        color = b.get("color", "#2f6b46")
        title_fa = html.escape(b.get("titleFa", ""))
        title_en = html.escape(b.get("titleEn", ""))
        hdr = title_en if lang == "en" else title_fa
        sub = "" if lang == "en" else f'<span class="b-sub">{title_en}</span>'
        items_html = []
        for it in b.get("items", []):
            txt = html.escape(it.get("en", "") if lang == "en" else it.get("fa", ""))
            items_html.append(f'<li><span class="dot" style="background:{color}"></span><span>{txt}</span></li>')
        return f"""
        <div class="branch" style="border-color:{color}">
          <div class="b-head" style="background:{color}">
            <span class="b-title">{hdr}</span>
            {sub}
          </div>
          <ul>{"".join(items_html)}</ul>
        </div>"""

    title = html.escape(mod.get("titleEn", "") if lang == "en" else mod.get("titleFa", ""))
    subtitle = html.escape(mod.get("subtitleEn", "") if lang == "en" else mod.get("subtitleFa", ""))
    order = mod.get("order", 1)
    direction = "ltr" if lang == "en" else "rtl"
    badge = f"Session {order} of 16 • Medical Virology" if lang == "en" else f"جلسه {order} از ۱۶ • ویروس‌شناسی پزشکی"
    credits = (
        "SEMUMS • Dr. Hadi Ghaffari • Shayan Zahmatkesh, Setayesh Javidpour"
        if lang == "en"
        else "دانشگاه علوم پزشکی سمنان • استاد: دکتر هادی غفاری • نویسندگان: شایان زحمت‌کش، ستایش جاویدپور"
    )

    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8">
<style>
  @page {{ size: A4 landscape; margin: 0; }}
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0;
    width: 297mm; height: 210mm;
    overflow: hidden;
    background: linear-gradient(135deg, #f6faf6 0%, #eaf2ea 100%);
    font-family: "Vazirmatn", "Segoe UI", Tahoma, Arial, sans-serif;
    color: #1b2a1f;
  }}
  .page {{
    position: relative;
    width: 297mm; height: 210mm;
    padding: 8mm 9mm 9mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .top-bar {{
    position: absolute; top: 0; left: 0; right: 0; height: 2.5mm;
    background: linear-gradient(90deg, #2f6b46, #1d6b60, #2b5c8f);
  }}
  .stage {{
    position: relative;
    flex: 1;
    display: grid;
    grid-template-columns: 1fr 64mm 1fr;
    align-items: center;
    gap: 11mm;
  }}
  svg.conn {{
    position: absolute; inset: 0; width: 100%; height: 100%;
    pointer-events: none; z-index: 1;
  }}
  .col {{
    display: flex;
    flex-direction: column;
    gap: 3.8mm;
    z-index: 3;
  }}
  .hub {{
    z-index: 4;
    background: linear-gradient(135deg, #35764e 0%, #204d33 100%);
    color: #ffffff;
    border-radius: 5.5mm;
    padding: 5.5mm 4.5mm;
    text-align: center;
    box-shadow: 0 4mm 10mm rgba(31, 61, 41, 0.24);
    border: 0.7mm solid rgba(255,255,255,0.28);
  }}
  .hub-badge {{
    display: inline-block;
    background: rgba(255,255,255,0.20);
    padding: 1mm 3.2mm;
    border-radius: 99px;
    font-size: 7.5pt;
    font-weight: 700;
    margin-bottom: 2.2mm;
  }}
  .hub h1 {{
    margin: 0 0 2mm;
    font-size: 13.5pt;
    font-weight: 900;
    line-height: 1.4;
  }}
  .hub p {{
    margin: 0;
    font-size: 8.5pt;
    line-height: 1.45;
    opacity: 0.94;
  }}
  .branch {{
    background: #ffffff;
    border: 0.55mm solid #2f6b46;
    border-radius: 3.6mm;
    overflow: hidden;
    box-shadow: 0 1.4mm 3.6mm rgba(25, 50, 34, 0.08);
  }}
  .b-head {{
    color: #ffffff;
    padding: 1.8mm 3.2mm;
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 2mm;
  }}
  .b-title {{ font-size: 9.2pt; font-weight: 800; line-height: 1.3; }}
  .b-sub {{ font-size: 6.8pt; opacity: 0.88; font-family: "Segoe UI", Arial, sans-serif; direction: ltr; }}
  .branch ul {{
    list-style: none;
    margin: 0;
    padding: 2mm 3mm 2.3mm;
    display: flex;
    flex-direction: column;
    gap: 1.3mm;
  }}
  .branch li {{
    display: flex;
    align-items: flex-start;
    gap: 1.8mm;
    font-size: 7.7pt;
    line-height: 1.42;
    color: #1f2e24;
  }}
  .dot {{
    width: 1.7mm; height: 1.7mm;
    border-radius: 50%;
    margin-top: 1.5mm;
    flex-shrink: 0;
  }}
  .footer {{
    text-align: center;
    font-size: 7.2pt;
    font-weight: 700;
    color: #4f6354;
    padding-top: 2mm;
    border-top: 0.3mm dashed #c5d5c6;
  }}
</style>
</head>
<body>
  <div class="page">
    <div class="top-bar"></div>
    <div class="stage" id="stage">
      <svg class="conn" id="conn"></svg>
      <div class="col">{"".join(render_branch(b) for b in right_branches)}</div>
      <div class="hub" id="hub">
        <h1>{title}</h1>
        <p>{subtitle}</p>
      </div>
      <div class="col">{"".join(render_branch(b) for b in left_branches)}</div>
    </div>
    <div class="footer">{credits}</div>
  </div>
  <script>
    const stage = document.getElementById('stage');
    const hub = document.getElementById('hub');
    const svg = document.getElementById('conn');
    const sr = stage.getBoundingClientRect();
    svg.setAttribute('viewBox', `0 0 ${{sr.width}} ${{sr.height}}`);
    const hr = hub.getBoundingClientRect();
    const hLeft = hr.left - sr.left;
    const hRight = hr.right - sr.left;
    const hCy = (hr.top + hr.bottom) / 2 - sr.top;
    const out = [];
    document.querySelectorAll('.branch').forEach(el => {{
      const r = el.getBoundingClientRect();
      const color = el.style.borderColor || '#2f6b46';
      const cCy = (r.top + r.bottom) / 2 - sr.top;
      const cLeft = r.left - sr.left;
      const cRight = r.right - sr.left;
      const x1 = (cRight <= hLeft + 6) ? hLeft : hRight;
      const x2 = (cRight <= hLeft + 6) ? cRight : cLeft;
      const dx = (x2 - x1) * 0.52;
      out.push(`<path d="M ${{x1}} ${{hCy}} C ${{x1+dx}} ${{hCy}}, ${{x2-dx}} ${{cCy}}, ${{x2}} ${{cCy}}" fill="none" stroke="${{color}}" stroke-width="2.6" stroke-opacity="0.72"/>`);
      out.push(`<circle cx="${{x2}}" cy="${{cCy}}" r="3.6" fill="${{color}}"/>`);
    }});
    svg.innerHTML = out.join('');
  </script>
</body>
</html>"""


def set_rtl_paragraph(paragraph) -> None:
    """Apply Word XML bidi/RTL properties to a paragraph for crisp Persian alignment."""
    pPr = paragraph._p.get_or_add_pPr()
    bidi = OxmlElement("w:bidi")
    pPr.append(bidi)
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT


def set_cell_shading(cell, hex_color: str) -> None:
    hex_clean = hex_color.lstrip("#")
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_clean}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def build_a4_landscape_docx(mod: dict[str, Any], png_path: Path, out_docx: Path) -> None:
    """Create an A4 Landscape Word document (.docx) with mindmap image + editable outline."""
    doc = Document()

    # Configure A4 Landscape (29.7cm x 21.0cm) with 1.0cm margins
    section = doc.sections[0]
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width = Cm(29.7)
    section.page_height = Cm(21.0)
    section.top_margin = Cm(0.9)
    section.bottom_margin = Cm(0.9)
    section.left_margin = Cm(1.0)
    section.right_margin = Cm(1.0)

    # Set default font
    normal = doc.styles["Normal"]
    normal.font.name = "Tahoma"
    normal.font.size = Pt(10)

    # Page 1: Title + High-Res Mindmap Image
    p_title = doc.add_paragraph()
    set_rtl_paragraph(p_title)
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(4)
    r1 = p_title.add_run(f"مایندمپ {mod['titleFa']}  |  {mod['titleEn']}")
    r1.bold = True
    r1.font.size = Pt(13)
    r1.font.color.rgb = RGBColor(0x2F, 0x6B, 0x46)

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(2)
    p_img.paragraph_format.space_after = Pt(0)
    p_img.add_run().add_picture(str(png_path), width=Cm(25.2))

    # Page 2: Editable Structured Summary Outline
    doc.add_page_break()
    p_h2 = doc.add_paragraph()
    set_rtl_paragraph(p_h2)
    p_h2.paragraph_format.space_after = Pt(6)
    rh = p_h2.add_run(f"ساختار قابل ویرایش شاخه‌های مایندمپ — {mod['titleFa']}")
    rh.bold = True
    rh.font.size = Pt(13)
    rh.font.color.rgb = RGBColor(0x2F, 0x6B, 0x46)

    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    headers = ["شاخهٔ اصلی", "نکات کلیدی و امتحانی (فارسی)", "Key Points (English)"]
    col_widths = [Cm(5.8), Cm(12.2), Cm(9.5)]
    hdr_cells = table.rows[0].cells
    for idx, text in enumerate(headers):
        hdr_cells[idx].width = col_widths[idx]
        set_cell_shading(hdr_cells[idx], "2f6b46")
        p = hdr_cells[idx].paragraphs[0]
        if idx < 2:
            set_rtl_paragraph(p)
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for b in mod.get("branches", []):
        row_cells = table.add_row().cells
        for idx in range(3):
            row_cells[idx].width = col_widths[idx]
        set_cell_shading(row_cells[0], "edf4ee")

        p0 = row_cells[0].paragraphs[0]
        set_rtl_paragraph(p0)
        r0 = p0.add_run(f"{b['titleFa']}\n({b['titleEn']})")
        r0.bold = True
        r0.font.size = Pt(9.5)

        p1 = row_cells[1].paragraphs[0]
        set_rtl_paragraph(p1)
        fa_lines = "\n".join(f"• {it['fa']}" for it in b.get("items", []))
        r1 = p1.add_run(fa_lines)
        r1.font.size = Pt(9)

        p2 = row_cells[2].paragraphs[0]
        p2.alignment = WD_ALIGN_PARAGRAPH.LEFT
        en_lines = "\n".join(f"• {it['en']}" for it in b.get("items", []))
        r2 = p2.add_run(en_lines)
        r2.font.size = Pt(8.5)

    p_foot = doc.add_paragraph()
    set_rtl_paragraph(p_foot)
    p_foot.paragraph_format.space_before = Pt(8)
    rf = p_foot.add_run("پورتال جامع ویروس‌شناسی پزشکی • دانشگاه علوم پزشکی سمنان • استاد: دکتر هادی غفاری • نویسندگان: شایان زحمت‌کش، ستایش جاویدپور")
    rf.font.size = Pt(8.5)
    rf.font.color.rgb = RGBColor(0x5A, 0x6F, 0x60)

    out_docx.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_docx))


def launch_browser(p):
    """Launch Chromium via Playwright, falling back to system Edge/Chrome on Windows."""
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


def export_sessions(target_ids: list[str] | None = None, lang: str = "fa") -> list[Path]:
    data = load_mindmap_data()
    ordered = sorted(data.keys(), key=lambda k: data[k].get("order", 0))
    if target_ids:
        ordered = [k for k in ordered if k in target_ids or data[k].get("fileKey") in target_ids]

    generated: list[Path] = []
    with sync_playwright() as p:
        browser = launch_browser(p)
        page = browser.new_page(viewport={"width": 1123, "height": 794}, device_scale_factor=2)

        for mod_id in ordered:
            mod = data[mod_id]
            file_key = mod.get("fileKey", mod_id)
            out_dir = EXPORT_ROOT / file_key
            out_dir.mkdir(parents=True, exist_ok=True)

            html_str = build_a4_html(mod, lang=lang)
            with tempfile.NamedTemporaryFile("w", suffix=".html", encoding="utf-8", delete=False) as tf:
                tf.write(html_str)
                tmp_path = Path(tf.name)

            try:
                page.goto(tmp_path.as_uri(), wait_until="load")
                page.wait_for_timeout(120)

                png_path = out_dir / f"{file_key}_mindmap.png"
                pdf_path = out_dir / f"{file_key}_mindmap.pdf"
                docx_path = out_dir / f"{file_key}_mindmap.docx"

                page.screenshot(path=str(png_path), full_page=False)
                page.pdf(
                    path=str(pdf_path),
                    format="A4",
                    landscape=True,
                    print_background=True,
                    margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                )
                build_a4_landscape_docx(mod, png_path, docx_path)
                generated.extend([png_path, pdf_path, docx_path])
                print(f"[OK] {file_key}: PNG + PDF (A4 landscape) + DOCX (A4 landscape)")
            finally:
                tmp_path.unlink(missing_ok=True)

        browser.close()
    return generated


if __name__ == "__main__":
    args = sys.argv[1:]
    export_sessions(args if args else None)
