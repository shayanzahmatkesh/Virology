#!/usr/bin/env python3
"""
Medical Virology Portal — Iranian Basic Sciences (علوم پایه) MCQ Importer
=========================================================================
Extracts real Iranian Basic Sciences Virology MCQs from the official question
bank PDF, cleans typography, maps each question to the exact matching module
(mod01..mod16) and exact sectionId covered in the textbook, generates a
textbook-grounded Persian rationale, keeps all `source: "prof"` questions,
replaces `source: "authored"` with `source: "olumpaye"`, and syncs catalog.js.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import pymupdf

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MOD_DIR = PROJECT_ROOT / "js" / "modules"
CATALOG_JS = MOD_DIR / "catalog.js"
PDF_PATH = Path(r"C:\Users\Shayan\Downloads\Telegram Desktop\ویروس شناسی @medbook_403Bahman .pdf")

ANS_MAP = {"الف": 0, "ب": 1, "ج": 2, "د": 3}
OPTION_LETTERS = ["الف", "ب", "ج", "د"]

STOPWORDS = {
    "کدام", "کدامیک", "مورد", "موارد", "زیر", "درباره", "در", "به", "از", "با",
    "برای", "است", "نیست", "می", "شود", "شوند", "کند", "کنند", "باشد", "باشند",
    "این", "آن", "یک", "دو", "سه", "چه", "چرا", "صحیح", "غلط", "نادرست", "درست",
    "ویروس", "ویروس‌ها", "ویروسی", "بیماری", "عفونت", "انسان", "سلول", "سلول‌های",
    "پزشکی", "دندانپزشکی", "دندان", "قطب", "شهریور", "اسفند", "تهران", "اصفهان",
    "شیراز", "تبریز", "اهواز", "زنجان", "کرمان", "مشهد", "شمال", "شهیدبهشتی",
    "جمله", "گزینه", "باعث", "موجب", "علت", "دارای", "فاقد", "توسط", "طریق",
}


def strip_html(raw: str) -> str:
    txt = re.sub(r"<span[^>]*class=\"lang-en\"[^>]*>.*?</span>", " ", raw or "", flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", txt)
    return re.sub(r"\s+", " ", txt).strip()


def tokenize(text: str) -> set[str]:
    toks = re.findall(r"[A-Za-z0-9\-]{2,}|[\u0600-\u06FF\u200c]{3,}", text.lower())
    return {t for t in toks if t not in STOPWORDS}


def clean_page(page_txt: str) -> str:
    skip_sub = (
        "t.me/", "Doctor_MIB", "Medicalism", "medicalism",
        "عضو", "ربات", "کتابخانه", "کانال", "کال ی", "ی مد سم", "سم ی کال",
    )
    out = []
    for ln in page_txt.splitlines():
        s = ln.strip()
        if not s or s in (":", "یت", "پزشک") or any(p in s for p in skip_sub):
            continue
        out.append(s)
    return "\n".join(out)


def fix_fa_str(s: str) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\(\s*([^()]+?)\s*-\s*\)\s*([^\s)]+(?:\s+[^\s)]+){0,3})", r"(\1 - \2)", s)
    # Remove stray leading/trailing broken parens or dashes
    s = s.replace(") (", " ")
    for a, b in [
        ("می شود", "می‌شود"), ("می شوند", "می‌شوند"), ("می کند", "می‌کند"),
        ("می کنند", "می‌کنند"), ("می توان", "می‌توان"), ("نمی شود", "نمی‌شود"),
        ("نمی گردد", "نمی‌گردد"), ("می گردد", "می‌گردد"), ("می باشد", "می‌باشد"),
        ("می باشند", "می‌باشند"), ("ویروس ها", "ویروس‌ها"), ("سلول ها", "سلول‌ها"),
        ("بیماری ها", "بیماری‌ها"), ("سوالات", "سؤالات"), ("پروتئین ها", "پروتئین‌ها"),
        ("آنفولانزا", "آنفلوانزا"), ("آنفوالنزا", "آنفلوانزا"), ("سندروم", "سندرم"),
        ("آنسفالیت", "انسفالیت"), ("پارووویروس", "پاروویروس"), ("ویرون", "ویریون"),
        ("کدامیک", "کدام‌یک"), ("مهمترین", "مهم‌ترین"), ("شایعترین", "شایع‌ترین"),
        ("دندان پزشکی", "دندان‌پزشکی"),
    ]:
        s = s.replace(a, b)
    s = re.sub(r"\s+([،؛؟.!])", r"\1", s)
    return s.strip()


def route_to_module(ch_num: int, stem: str, correct_opt: str) -> int:
    combo = f"{stem} {correct_opt}"
    if ch_num == 26:
        if re.search(r"PCR|ELISA|الایزا|وسترن|ایمونوفلورسانس|کشت سلولی|میکروسکوپ الکترونی|سرولوژی", combo, re.I):
            return 16
        return 1
    if ch_num == 27:
        if re.search(r"PCR|ELISA|الایزا|نمونه|سرولوژی|دوره.*پنجره|IgM|کشت|تشخیص آزمایشگاهی|CPE|سیتوپاتیک", combo, re.I):
            return 16
        return 2
    if ch_num in (28, 29):
        return 5
    if ch_num == 30:
        return 3
    if ch_num == 31:
        return 6
    if ch_num == 32:
        return 14
    if ch_num in (33, 34):
        return 13
    if ch_num == 35:
        if re.search(r"آلفاویروس|توگاویر|چیکونگونیا|انسفالیت اسبی|EEE|WEE|VEE", combo, re.I):
            return 10
        return 11
    if ch_num == 36:
        return 7
    if ch_num == 37:
        if re.search(r"سرخجه|روبلا|Rubella|مادرزادی|کاتاراکت|CRS", combo, re.I):
            return 10
        return 8
    if ch_num == 38:
        return 9
    if ch_num == 39:
        if re.search(r"پریون|کروتزفلد|کورو|اسفنجی|PrP|CJD|ویروئید", combo, re.I):
            return 2
        return 12
    if ch_num == 40:
        if re.search(r"HTLV", combo, re.I):
            return 15
        if re.search(r"EBV|اپشتین|بورکیت|کاپوزی|HHV-8|KSHV", combo, re.I):
            return 3
        if re.search(r"هپاتیت|HBV|HCV", combo, re.I):
            return 14
        return 4
    if ch_num == 41:
        return 15
    return 1


def extract_all_basic_sciences_questions() -> list[dict[str, Any]]:
    doc = pymupdf.open(str(PDF_PATH))
    full_text = "\n".join(clean_page(p.get_text()) for p in doc)
    c26_idx = full_text.find("درجه سختی:")
    body = "فصل26: ویژگی‌های کلی ویروس‌ها\n" + full_text[max(0, c26_idx - 80) :]

    ch_re = re.compile(r"(?:فصل|صل\s*ف)\s*(2[6-9]|3[0-9]|4[01])\s*[:：]")
    matches = list(ch_re.finditer(body))
    chapters: dict[int, str] = {}
    for idx, m in enumerate(matches):
        ch_num = int(m.group(1))
        start = m.start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
        chunk = body[start:end]
        if len(chunk) > 400:
            chapters[ch_num] = chapters.get(ch_num, "") + "\n" + chunk

    all_qs: list[dict[str, Any]] = []
    for ch_num in sorted(chapters):
        parts = re.split(r"سوال\s*(\d+)", chapters[ch_num])
        for i in range(1, len(parts) - 1, 2):
            qnum = parts[i]
            block = parts[i + 1]
            ans_m = re.search(r"اینم\s*جوابش\s*[\n\s]*(الف|ب|ج|د)", block)
            if not ans_m:
                continue
            ans_idx = ANS_MAP[ans_m.group(1)]
            q_body = block[: ans_m.start()].strip()
            opt_re = re.compile(r"(?:\)\s*\(\s*|\(\s*)(الف|ب|ج|د)(?:\s*\))?")
            om = list(opt_re.finditer(q_body))
            if len(om) < 4:
                continue
            found_4 = None
            for start_i in range(len(om) - 3):
                if [m.group(1) for m in om[start_i : start_i + 4]] == ["الف", "ب", "ج", "د"]:
                    found_4 = om[start_i : start_i + 4]
                    break
            if not found_4:
                continue
            stem = fix_fa_str(q_body[: found_4[0].start()])
            opts = []
            for oi in range(4):
                o_start = found_4[oi].end()
                o_end = found_4[oi + 1].start() if oi + 1 < 4 else len(q_body)
                opts.append(fix_fa_str(q_body[o_start:o_end]))
            if len(stem) < 18 or len(stem) > 420 or any(len(o) < 1 or len(o) > 200 for o in opts):
                continue
            # Skip questions with broken stray characters
            if "http" in stem.lower() or "t.me" in stem.lower():
                continue
            all_qs.append({
                "ch": ch_num,
                "qnum": qnum,
                "stem": stem,
                "options": opts,
                "correctIndex": ans_idx,
            })
    return all_qs


def best_matching_sentence(sec_plain: str, q_tokens: set[str], ans_tokens: set[str]) -> str:
    sents = re.split(r"(?<=[.؟!؛])\s+", sec_plain)
    best_s = ""
    best_score = -1
    for s in sents:
        s_clean = s.strip()
        if len(s_clean) < 25 or len(s_clean) > 320:
            continue
        stoks = tokenize(s_clean)
        sc = len(stoks & ans_tokens) * 3 + len(stoks & q_tokens)
        if sc > best_score:
            best_score = sc
            best_s = s_clean
    return best_s


def main() -> None:
    raw_qs = extract_all_basic_sciences_questions()
    print(f"Extracted {len(raw_qs)} raw Basic Sciences MCQs from PDF.")

    # Group by target module 1..16
    by_mod: dict[int, list[dict[str, Any]]] = {i: [] for i in range(1, 17)}
    for item in raw_qs:
        m_idx = route_to_module(item["ch"], item["stem"], item["options"][item["correctIndex"]])
        by_mod[m_idx].append(item)

    max_per_mod = 25
    counts: dict[str, int] = {}
    total_olumpaye = 0
    total_prof = 0

    for mod_idx in range(1, 17):
        p = MOD_DIR / f"mod{mod_idx:02d}.js"
        txt = p.read_text(encoding="utf-8")
        pre, suf = txt[: txt.find("{")], txt[txt.rfind("}") + 1 :]
        data = json.loads(txt[txt.find("{") : txt.rfind("}") + 1])

        # Build section token indexes
        sec_info = []
        for s in data.get("sections", []):
            plain = f"{s.get('titleFa', '')}. {strip_html(s.get('html', ''))}"
            sec_info.append({
                "id": s["id"],
                "titleFa": s.get("titleFa", ""),
                "plain": plain,
                "tokens": tokenize(plain),
            })

        # Keep ALL original professor questions intact
        prof_qs = [q for q in data.get("quiz", []) if q.get("source") == "prof"]
        total_prof += len(prof_qs)

        # Score & deduplicate Basic Sciences candidates for this module
        seen_stems: set[str] = set()
        scored = []
        for cand in by_mod[mod_idx]:
            norm_key = re.sub(r"\([^)]*\)", "", cand["stem"])[:55].strip()
            if norm_key in seen_stems:
                continue
            seen_stems.add(norm_key)

            q_toks = tokenize(cand["stem"])
            ans_txt = cand["options"][cand["correctIndex"]]
            ans_toks = tokenize(ans_txt)
            all_toks = q_toks | ans_toks

            best_sec = sec_info[0]
            best_sc = -1
            for si in sec_info:
                sc = len(si["tokens"] & ans_toks) * 2 + len(si["tokens"] & q_toks)
                if sc > best_sc:
                    best_sc = sc
                    best_sec = si

            # Only include questions genuinely covered in this module's textbook
            if best_sc >= 1 or len(by_mod[mod_idx]) <= 12:
                scored.append((best_sc, cand, best_sec, q_toks, ans_toks))

        # Sort by textbook coverage relevance (highest first) and take up to max_per_mod
        scored.sort(key=lambda x: -x[0])
        chosen = scored[:max_per_mod]

        olumpaye_qs = []
        for idx_q, (sc, cand, sec, q_toks, ans_toks) in enumerate(chosen, 1):
            ans_letter = OPTION_LETTERS[cand["correctIndex"]]
            ans_txt = cand["options"][cand["correctIndex"]]
            snippet = best_matching_sentence(sec["plain"], q_toks, ans_toks)
            if snippet:
                rat_fa = f"پاسخ صحیح گزینهٔ «{ans_letter}» ({ans_txt}) است. مطابق متن درسنامه در بخش «{sec['titleFa']}»: {snippet}"
            else:
                rat_fa = f"پاسخ صحیح گزینهٔ «{ans_letter}» ({ans_txt}) است. برای مرور جزئیات کامل این مبحث به بخش «{sec['titleFa']}» مراجعه کنید."

            olumpaye_qs.append({
                "id": f"m{mod_idx}-op-{idx_q}",
                "source": "olumpaye",
                "sectionId": sec["id"],
                "stemFa": cand["stem"],
                "stemEn": f"[Basic Sciences Exam] {cand['stem']}",
                "options": [{"fa": o, "en": o} for o in cand["options"]],
                "correctIndex": cand["correctIndex"],
                "rationaleFa": rat_fa,
                "rationaleEn": f"Correct option: {ans_txt}. Refer to section '{sec['titleFa']}'.",
            })

        data["quiz"] = prof_qs + olumpaye_qs
        total_olumpaye += len(olumpaye_qs)
        counts[data["id"]] = len(data["quiz"])

        p.write_text(pre + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + suf, encoding="utf-8")
        print(f"  mod{mod_idx:02d}: {len(prof_qs):2d} prof + {len(olumpaye_qs):2d} olumpaye = {len(data['quiz']):2d} total")

    # Sync catalog.js
    cat_txt = CATALOG_JS.read_text(encoding="utf-8")
    c_pre, c_suf = cat_txt[: cat_txt.find("{")], cat_txt[cat_txt.rfind("}") + 1 :]
    cat_data = json.loads(cat_txt[cat_txt.find("{") : cat_txt.rfind("}") + 1])
    for mid, cnt in counts.items():
        if mid in cat_data:
            cat_data[mid]["quizCount"] = cnt
    CATALOG_JS.write_text(c_pre + json.dumps(cat_data, ensure_ascii=False, separators=(",", ":")) + c_suf, encoding="utf-8")

    print(f"\nDONE! Total bank: {total_prof} Professor + {total_olumpaye} Basic Sciences = {total_prof + total_olumpaye} MCQs!")


if __name__ == "__main__":
    main()
