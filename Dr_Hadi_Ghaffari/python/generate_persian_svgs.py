#!/usr/bin/env python3
"""
Medical Virology Portal — Persian RTL Supplemental Vector Diagrams Generator
============================================================================
Generates crisp Persian (RTL, Vazirmatn) versions of ALL 32 supplemental SVGs
into `figures/supplemental/fa/*.svg`, while keeping the English versions in
`figures/supplemental/*.svg` intact for English mode.
"""

from __future__ import annotations

import html
import textwrap
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FA_SVG_DIR = PROJECT_ROOT / "figures" / "supplemental" / "fa"

PERSIAN_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa_num(n: int | str) -> str:
    return str(n).translate(PERSIAN_DIGITS)


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def top_rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    return (
        f"M {x + r:.1f} {y:.1f} "
        f"H {x + w - r:.1f} "
        f"A {r:.1f} {r:.1f} 0 0 1 {x + w:.1f} {y + r:.1f} "
        f"V {y + h:.1f} "
        f"H {x:.1f} "
        f"V {y + r:.1f} "
        f"A {r:.1f} {r:.1f} 0 0 1 {x + r:.1f} {y:.1f} Z"
    )


def wrap_fa(text: str, max_chars: int) -> list[str]:
    lines = textwrap.wrap(text.strip(), width=max(12, max_chars), break_long_words=False, break_on_hyphens=False)
    return lines or [text.strip()]


def render_fa_card_svg(
    title: str,
    subtitle: str,
    cards: list[dict[str, Any]],
    sequential: bool = False,
) -> str:
    """Render a crisp RTL Persian 2- or 4-card vector schematic (ordered right-to-left)."""
    n = len(cards)
    W, H = 1600, 900
    margin_x = 56
    gap = 48 if sequential else 28
    card_w = (W - 2 * margin_x - (n - 1) * gap) / n
    card_y = 208
    header_h = 84
    card_h = 582
    body_top = card_y + header_h + 30
    body_max_y = card_y + card_h - 24
    radius = 20

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" direction="rtl">',
        "  <defs>",
        '    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">',
        '      <stop offset="0%" stop-color="#f8fbf8"/>',
        '      <stop offset="100%" stop-color="#eaf1ea"/>',
        "    </linearGradient>",
        '    <filter id="cardShadow" x="-6%" y="-6%" width="112%" height="114%">',
        '      <feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#1f3d29" flood-opacity="0.09"/>',
        "    </filter>",
        '    <marker id="flowArrowRtl" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" refX="11" refY="7" orient="auto">',
        '      <path d="M1,1 L13,7 L1,13 L4,7 Z" fill="#2f6b46"/>',
        "    </marker>",
        "  </defs>",
        f'  <rect width="{W}" height="{H}" fill="url(#bg)"/>',
        '  <rect x="0" y="0" width="1600" height="8" fill="#2f6b46"/>',
        f'  <text x="800" y="90" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="38" font-weight="800" fill="#1b3022" text-anchor="middle">{esc(title)}</text>',
        f'  <text x="800" y="138" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="21" font-weight="500" fill="#4f6354" text-anchor="middle">{esc(subtitle)}</text>',
    ]

    mode_label = "مسیر مرحله‌به‌مرحله" if sequential else "نمای مقایسه‌ای"
    parts.append(
        f'  <rect x="685" y="158" width="230" height="30" rx="15" fill="#dce8dc"/>'
        f'  <text x="800" y="179" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="14" font-weight="700" fill="#2f6b46" text-anchor="middle">{mode_label}</text>'
    )

    # Order cards Right-to-Left (card 0 on far right, card n-1 on far left)
    for idx, card in enumerate(cards):
        pos_from_left = (n - 1) - idx
        cx = margin_x + pos_from_left * (card_w + gap)
        color = card.get("color", "#2f6b46")
        header = card["header"]
        bullets = card["bullets"]

        parts.append(
            f'  <rect x="{cx:.1f}" y="{card_y}" width="{card_w:.1f}" height="{card_h}" rx="{radius}" '
            f'fill="#ffffff" stroke="#d0ddd0" stroke-width="2" filter="url(#cardShadow)"/>'
        )
        parts.append(f'  <path d="{top_rounded_rect_path(cx, card_y, card_w, header_h, radius)}" fill="{color}"/>')

        # Step badge on top-right inside header for sequential pathways
        hdr_cx = cx + card_w / 2
        if sequential:
            bx = cx + card_w - 30
            by = card_y + header_h / 2
            parts.append(f'  <circle cx="{bx:.1f}" cy="{by:.1f}" r="16" fill="rgba(255,255,255,0.24)"/>')
            parts.append(
                f'  <text x="{bx:.1f}" y="{by + 6:.1f}" font-family="Vazirmatn, Tahoma, Arial, sans-serif" '
                f'font-size="17" font-weight="800" fill="#ffffff" text-anchor="middle">{fa_num(idx + 1)}</text>'
            )
            hdr_cx = cx + (card_w - 34) / 2

        hdr_fs = 23 if n == 2 else (20 if len(header) <= 22 else 17.5)
        parts.append(
            f'  <text x="{hdr_cx:.1f}" y="{card_y + header_h / 2 + 7:.1f}" '
            f'font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="{hdr_fs}" '
            f'font-weight="800" fill="#ffffff" text-anchor="middle">{esc(header)}</text>'
        )

        # RTL right-aligned bullets with dynamic font sizing
        pad_right = 24
        dot_x = cx + card_w - pad_right - 5
        text_x = cx + card_w - pad_right - 22
        max_chars = 56 if n == 2 else 28

        body_fs = 21 if n == 2 else 18.5
        while body_fs >= 14.5:
            line_h = body_fs * 1.5
            para_gap = body_fs * 0.9
            scale_chars = int(max_chars * (18.5 / body_fs))
            wrapped = [wrap_fa(b, scale_chars) for b in bullets]
            needed = sum(len(w) for w in wrapped) * line_h + max(0, len(wrapped) - 1) * para_gap
            if body_top + needed <= body_max_y:
                break
            body_fs -= 0.75

        line_h = body_fs * 1.5
        para_gap = body_fs * 0.9
        scale_chars = int(max_chars * (18.5 / body_fs))
        wrapped = [wrap_fa(b, scale_chars) for b in bullets]

        cur_y = body_top + body_fs
        for bi, lines in enumerate(wrapped):
            if bi > 0:
                div_y = cur_y - body_fs - para_gap * 0.45
                parts.append(
                    f'  <line x1="{cx + 22:.1f}" y1="{div_y:.1f}" x2="{cx + card_w - 22:.1f}" y2="{div_y:.1f}" '
                    f'stroke="#edf3ed" stroke-width="1.5"/>'
                )
            parts.append(f'  <circle cx="{dot_x:.1f}" cy="{cur_y - body_fs * 0.34:.1f}" r="5" fill="{color}"/>')
            for line in lines:
                parts.append(
                    f'  <text x="{text_x:.1f}" y="{cur_y:.1f}" '
                    f'font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="{body_fs:.1f}" '
                    f'font-weight="500" fill="#1f2e24" text-anchor="start" direction="rtl">{esc(line)}</text>'
                )
                cur_y += line_h
            cur_y += para_gap

        # RTL Arrow pointing LEFT from card idx to card idx+1
        if sequential and idx < n - 1:
            ax1 = cx - 8
            ax2 = cx - gap + 10
            ay = card_y + card_h / 2
            parts.append(
                f'  <line x1="{ax1:.1f}" y1="{ay:.1f}" x2="{ax2:.1f}" y2="{ay:.1f}" '
                f'stroke="#2f6b46" stroke-width="4" stroke-linecap="round" marker-end="url(#flowArrowRtl)"/>'
            )

    parts.append(
        '  <text x="800" y="858" font-family="Vazirmatn, Tahoma, Arial, sans-serif" '
        'font-size="15" font-weight="700" fill="#6b7f70" text-anchor="middle">'
        'پورتال جامع ویروس‌شناسی پزشکی  •  دانشگاه علوم پزشکی سمنان</text>'
    )
    parts.append("</svg>\n")
    return "\n".join(parts)


def build_serology_fa_svg() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f8fbf8"/>
      <stop offset="100%" stop-color="#eaf1ea"/>
    </linearGradient>
    <linearGradient id="windowGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#e9a23b" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="#e9a23b" stop-opacity="0.05"/>
    </linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#bg)"/>
  <rect x="0" y="0" width="1600" height="8" fill="#2f6b46"/>
  <text x="800" y="84" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="38" font-weight="800" text-anchor="middle" fill="#1b3022">دورهٔ پنجرهٔ سرولوژیک پس از عفونت حاد ویروسی</text>
  <text x="800" y="130" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="21" font-weight="500" text-anchor="middle" fill="#4f6354">الگوی کلاسیک: اوج زودرس RNA/آنتی‌ژن، صعود و افت گذرای IgM در نقاهت و ماندگاری طولانی‌مدت IgG</text>

  <rect x="130" y="175" width="1340" height="615" rx="22" fill="#ffffff" stroke="#d0ddd0" stroke-width="2"/>

  <rect x="235" y="220" width="255" height="450" fill="url(#windowGrad)"/>
  <line x1="490" y1="220" x2="490" y2="670" stroke="#c9841c" stroke-width="2" stroke-dasharray="8 6"/>
  <rect x="252" y="232" width="222" height="54" rx="10" fill="#fff7e6" stroke="#e2b45d" stroke-width="1.5"/>
  <text x="363" y="255" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="16" font-weight="800" text-anchor="middle" fill="#8c580a">دورهٔ پنجره (Window)</text>
  <text x="363" y="276" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="13" font-weight="600" text-anchor="middle" fill="#9c6818">آنتی‌بادی منفی • PCR/آنتی‌ژن مثبت</text>

  <line x1="235" y1="310" x2="1410" y2="310" stroke="#edf3ed" stroke-width="1.5"/>
  <line x1="235" y1="430" x2="1410" y2="430" stroke="#edf3ed" stroke-width="1.5"/>
  <line x1="235" y1="550" x2="1410" y2="550" stroke="#edf3ed" stroke-width="1.5"/>

  <line x1="235" y1="615" x2="1410" y2="615" stroke="#6c7f70" stroke-width="2" stroke-dasharray="10 7"/>
  <text x="1400" y="604" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="700" text-anchor="end" fill="#5e7263">آستانهٔ تشخیص آزمایشگاه</text>

  <line x1="235" y1="670" x2="1415" y2="670" stroke="#364a3c" stroke-width="3.5" stroke-linecap="round"/>
  <line x1="235" y1="670" x2="235" y2="215" stroke="#364a3c" stroke-width="3.5" stroke-linecap="round"/>
  <text x="825" y="760" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="21" font-weight="700" text-anchor="middle" fill="#1f2e24">زمان پس از مواجهه و عفونت →</text>
  <text x="172" y="445" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="20" font-weight="700" text-anchor="middle" fill="#1f2e24" transform="rotate(-90 172 445)">غلظت نسبی / تیتر</text>

  <path d="M 240 662 C 295 655, 340 440, 420 315 C 470 245, 540 265, 610 420 C 660 535, 720 635, 810 662" fill="none" stroke="#c0392b" stroke-width="7.5" stroke-linecap="round"/>
  <path d="M 240 665 L 440 665 C 500 662, 545 555, 615 415 C 665 320, 735 305, 800 375 C 885 465, 965 595, 1110 648 C 1210 664, 1310 665, 1405 665" fill="none" stroke="#d98218" stroke-width="7.5" stroke-linecap="round"/>
  <path d="M 240 666 L 545 666 C 625 662, 695 570, 785 430 C 865 305, 955 268, 1085 268 L 1405 274" fill="none" stroke="#2563a6" stroke-width="7.5" stroke-linecap="round"/>

  <rect x="445" y="216" width="235" height="36" rx="10" fill="#fdecea" stroke="#e4a9a2" stroke-width="1.5"/>
  <text x="562" y="240" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="17" font-weight="800" text-anchor="middle" fill="#a82a1e">آنتی‌ژن / RNA ویروس</text>

  <rect x="652" y="266" width="235" height="36" rx="10" fill="#fff5e4" stroke="#ecc07b" stroke-width="1.5"/>
  <text x="770" y="290" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="17" font-weight="800" text-anchor="middle" fill="#b3670c">IgM (عفونت حاد / گذرا)</text>

  <rect x="1080" y="216" width="275" height="36" rx="10" fill="#eaf2fc" stroke="#9fc1e8" stroke-width="1.5"/>
  <text x="1217" y="240" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="17" font-weight="800" text-anchor="middle" fill="#1d4f88">IgG (پایدار / ایمنی طولانی)</text>

  <line x1="362" y1="670" x2="362" y2="686" stroke="#364a3c" stroke-width="2.5"/>
  <line x1="650" y1="670" x2="650" y2="686" stroke="#364a3c" stroke-width="2.5"/>
  <line x1="940" y1="670" x2="940" y2="686" stroke="#364a3c" stroke-width="2.5"/>
  <line x1="1250" y1="670" x2="1250" y2="686" stroke="#364a3c" stroke-width="2.5"/>

  <text x="362" y="714" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="#4f6354">فاز حاد / پنجره</text>
  <text x="650" y="714" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="#4f6354">سروکانورژن</text>
  <text x="940" y="714" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="#4f6354">نقاهت (افت IgM)</text>
  <text x="1250" y="714" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="16" font-weight="700" text-anchor="middle" fill="#4f6354">ایمنی قدیمی (IgG+)</text>

  <text x="800" y="858" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="700" text-anchor="middle" fill="#6b7f70">پورتال جامع ویروس‌شناسی پزشکی  •  دانشگاه علوم پزشکی سمنان</text>
</svg>
"""


def build_hbv_fa_svg() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f8fbf8"/>
      <stop offset="100%" stop-color="#eaf1ea"/>
    </linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#bg)"/>
  <rect x="0" y="0" width="1600" height="8" fill="#2f6b46"/>
  <text x="800" y="82" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="36" font-weight="800" text-anchor="middle" fill="#1b3022">مقایسهٔ سرولوژی هپاتیت B: حاد بهبودیابنده در برابر مزمن</text>
  <text x="800" y="126" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="20" font-weight="500" text-anchor="middle" fill="#4f6354">افتراق طلایی امتحانی: دورهٔ پنجره (تنها IgM anti-HBc مثبت) در برابر مزمن‌شدن (HBsAg مثبت بیش از ۶ ماه)</text>

  <!-- RIGHT PANEL: ACUTE HBV -->
  <rect x="820" y="165" width="724" height="635" rx="20" fill="#ffffff" stroke="#d0ddd0" stroke-width="2"/>
  <path d="M 840 165 H 1524 A 20 20 0 0 1 1544 185 V 235 H 820 V 185 A 20 20 0 0 1 840 165 Z" fill="#2f6b46"/>
  <text x="1182" y="209" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="22" font-weight="800" text-anchor="middle" fill="#ffffff">هپاتیت B حاد بهبودیابنده (همراه با دورهٔ پنجره)</text>

  <rect x="1199" y="270" width="90" height="390" fill="#e9a23b" fill-opacity="0.18"/>
  <text x="1244" y="294" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="14" font-weight="800" text-anchor="middle" fill="#8c580a">دورهٔ پنجره</text>
  <text x="1244" y="313" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="12" font-weight="700" text-anchor="middle" fill="#8c580a">IgM anti-HBc+</text>

  <line x1="889" y1="660" x2="1499" y2="660" stroke="#364a3c" stroke-width="3"/>
  <line x1="889" y1="660" x2="889" y2="270" stroke="#364a3c" stroke-width="3"/>
  <path d="M 899 655 C 949 645, 984 355, 1054 340 C 1114 330, 1159 495, 1199 652" fill="none" stroke="#c0392b" stroke-width="6" stroke-linecap="round"/>
  <path d="M 1014 655 C 1074 640, 1124 390, 1209 380 C 1279 375, 1339 560, 1404 655" fill="none" stroke="#d98218" stroke-width="6" stroke-linecap="round"/>
  <path d="M 1034 656 C 1124 645, 1194 435, 1299 420 L 1489 420" fill="none" stroke="#6f42c1" stroke-width="5" stroke-dasharray="10 6" stroke-linecap="round"/>
  <path d="M 1284 655 C 1329 640, 1369 400, 1429 345 L 1489 345" fill="none" stroke="#2563a6" stroke-width="6" stroke-linecap="round"/>

  <text x="1030" y="325" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="16" font-weight="800" fill="#c0392b">HBsAg</text>
  <text x="1390" y="330" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="800" fill="#2563a6">Anti-HBs (بهبودی)</text>
  <text x="1320" y="408" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="14" font-weight="700" fill="#6f42c1">IgG anti-HBc</text>

  <text x="975" y="690" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="600" text-anchor="middle" fill="#4f6354">هفتهٔ ۴ تا ۱۲</text>
  <text x="1244" y="690" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="600" text-anchor="middle" fill="#4f6354">ماه ۴ تا ۶</text>
  <text x="1440" y="690" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="600" text-anchor="middle" fill="#4f6354">بیش از ۶ ماه</text>
  <rect x="854" y="715" width="656" height="62" rx="12" fill="#f1f7f2" stroke="#cfe0d1" stroke-width="1.5"/>
  <text x="1182" y="742" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2e24">الگوی بهبودی: Anti-HBs (+) و IgG anti-HBc (+) با HBsAg (−)</text>
  <text x="1182" y="764" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="14" font-weight="500" text-anchor="middle" fill="#4f6354">الگوی واکسیناسیون: فقط Anti-HBs (+) و منفی بودن anti-HBc</text>

  <!-- LEFT PANEL: CHRONIC HBV -->
  <rect x="56" y="165" width="724" height="635" rx="20" fill="#ffffff" stroke="#d0ddd0" stroke-width="2"/>
  <path d="M 76 165 H 760 A 20 20 0 0 1 780 185 V 235 H 56 V 185 A 20 20 0 0 1 76 165 Z" fill="#8f4a3f"/>
  <text x="418" y="209" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="22" font-weight="800" text-anchor="middle" fill="#ffffff">هپاتیت B مزمن (ماندگاری HBsAg بیش از ۶ ماه)</text>

  <line x1="436" y1="270" x2="436" y2="660" stroke="#8f4a3f" stroke-width="2" stroke-dasharray="8 6"/>
  <text x="444" y="294" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="14" font-weight="800" fill="#8f4a3f">مرز ۶ ماه</text>

  <line x1="125" y1="660" x2="735" y2="660" stroke="#364a3c" stroke-width="3"/>
  <line x1="125" y1="660" x2="125" y2="270" stroke="#364a3c" stroke-width="3"/>
  <path d="M 135 655 C 181 640, 221 335, 301 335 L 726 340" fill="none" stroke="#c0392b" stroke-width="6.5" stroke-linecap="round"/>
  <path d="M 246 655 C 301 640, 346 425, 416 420 C 481 420, 531 575, 596 655" fill="none" stroke="#d98218" stroke-width="5.5" stroke-linecap="round"/>
  <path d="M 261 656 C 336 645, 406 430, 506 415 L 726 415" fill="none" stroke="#6f42c1" stroke-width="5.5" stroke-dasharray="10 6" stroke-linecap="round"/>
  <line x1="136" y1="652" x2="726" y2="652" stroke="#2563a6" stroke-width="3" stroke-dasharray="5 6"/>

  <text x="310" y="320" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="800" fill="#c0392b">HBsAg (پایدار بیش از ۶ ماه)</text>
  <text x="550" y="402" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="14" font-weight="700" fill="#6f42c1">IgG anti-HBc (+)</text>
  <text x="615" y="640" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="14" font-weight="700" fill="#2563a6">Anti-HBs (−)</text>

  <text x="215" y="690" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="600" text-anchor="middle" fill="#4f6354">فاز حاد</text>
  <text x="436" y="690" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="600" text-anchor="middle" fill="#4f6354">ماه ششم</text>
  <text x="645" y="690" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="600" text-anchor="middle" fill="#4f6354">سال‌ها (مزمن)</text>
  <rect x="90" y="715" width="656" height="62" rx="12" fill="#fdf3f1" stroke="#e4c2bc" stroke-width="1.5"/>
  <text x="418" y="742" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="700" text-anchor="middle" fill="#5c2118">هپاتیت B مزمن: HBsAg (+) بیش از ۶ ماه، IgG anti-HBc (+) و Anti-HBs (−)</text>
  <text x="418" y="764" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="14" font-weight="500" text-anchor="middle" fill="#6e3b33">مثبت بودن HBeAg و بار بالای HBV DNA نشانهٔ سرایت‌پذیری شدید است</text>

  <text x="800" y="858" font-family="Vazirmatn, Tahoma, Arial, sans-serif" font-size="15" font-weight="700" text-anchor="middle" fill="#6b7f70">پورتال جامع ویروس‌شناسی پزشکی  •  دانشگاه علوم پزشکی سمنان</text>
</svg>
"""


FA_DIAGRAMS: dict[str, dict[str, Any]] = {
    "viral-replication-7steps.svg": {
        "title": "مراحل اصلی چرخهٔ تکثیر ویروس در سلول میزبان",
        "subtitle": "تکثیر اجباری درون‌سلولی از اتصال اختصاصی به گیرنده تا مونتاژ و رهایش ویریون‌های جدید",
        "sequential": True,
        "cards": [
            {"header": "اتصال و ورود", "color": "#2f6b46", "bullets": ["اتصال اختصاصی پروتئین سطحی ویروس به گیرندهٔ سلولی (تعیین‌کنندهٔ تروپیسم)", "ورود از راه ادغام غشایی (پوشش‌دار) یا اندوسیتوز وابسته به گیرنده", "مثال: gp120 به CD4 در HIV و اسپایک به ACE2 در کرونا"]},
            {"header": "پوشش‌برداری و دورهٔ خفا", "color": "#1d6b60", "bullets": ["جداشدن کپسید و آزادسازی ژنوم جهت شروع رونویسی", "دورهٔ خفا (Eclipse): عدم وجود ویریون عفونی کامل در داخل سلول", "سنتز پروتئین‌های زودرس (پلیمرازها و عوامل تنظیمی)"]},
            {"header": "سنتز ژنوم و پروتئین", "color": "#2b5c8f", "bullets": ["تکثیر اغلب DNA ویروس‌ها در هسته (استثنا: پاکس‌ویروس در سیتوپلاسم)", "تکثیر اغلب RNA ویروس‌ها در سیتوپلاسم (استثنا: آنفلوانزا و رتروویروس)", "ساخت پروتئین‌های دیررس ساختاری (کپسید و گلیکوپروتئین‌ها)"]},
            {"header": "مونتاژ و رهایش", "color": "#8f4a3f", "bullets": ["خودمونتاژی کپسومرها و بسته‌بندی ژنوم‌های جدید", "خروج ویروس‌های بدون پوشش عمدتاً با لیز و مرگ سلول میزبان", "خروج ویروس‌های پوشش‌دار با جوانه‌زنی از غشای پلاسمایی، ER یا هسته"]},
        ],
    },
    "prion-conversion.svg": {
        "title": "پاتوژنز پریون‌ها: تبدیل فضایی PrPᶜ به PrPˢᶜ",
        "subtitle": "ذرات پروتئینی عفونی فاقد اسید نوکلئیک عامل آنسفالوپاتی‌های اسفنجی قابل انتقال",
        "sequential": True,
        "cards": [
            {"header": "پروتئین طبیعی PrPᶜ", "color": "#2f6b46", "bullets": ["گلیکوپروتئین طبیعی غشای نورون‌ها با کدگذاری ژن میزبان", "ساختار فضایی غنی از مارپیچ آلفا (α-helix)", "محلول، مونومر و حساس به هضم پروتئازها (پروتئیناز K)"]},
            {"header": "تغییر ساختار فضایی", "color": "#7d6a22", "bullets": ["پروتئین بدتاخوردهٔ PrPˢᶜ به‌عنوان الگو عمل می‌کند", "تبدیل زنجیره‌ای PrPᶜ طبیعی به فرم بیماری‌زای غنی از صفحهٔ بتا (β-sheet)", "فاقد DNA یا RNA؛ مقاوم به اتوکلاو معمولی و اشعهٔ UV"]},
            {"header": "تجمع آمیلوئیدی", "color": "#8f4a3f", "bullets": ["تشکیل رشته‌های نامحلول و مقاوم به پروتئاز در بافت مغز", "عدم تحریک پاسخ التهابی یا تولید آنتی‌بادی در میزبان", "ایجاد واکوئلاسیون نورونی (نمای اسفنجی) و گلیوز"]},
            {"header": "سندرم‌های بالینی", "color": "#5b528c", "bullets": ["بیماری کروتزفلد-یاکوب (CJD) تک‌گیر، ارثی یا یاتروژنیک", "فرم واریانت (vCJD مرتبط با جنون گاوی)، کورو و بی‌خوابی کشندهٔ خانوادگی", "دمانس سریعاً پیشرونده، میوکلونوس و آتاکسی — همواره کشنده"]},
        ],
    },
    "herpes-latency-sites.svg": {
        "title": "هرپس‌ویروس‌های انسانی: محل نهفتگی و فعال‌شدن مجدد",
        "subtitle": "همهٔ اعضای هرپس‌ویریده نهفتگی مادام‌العمر ایجاد می‌کنند اما مخزن آناتومیک آن‌ها متفاوت است",
        "sequential": False,
        "cards": [
            {"header": "آلفا (HSV-1 و HSV-2)", "color": "#2f6b46", "bullets": ["نهفتگی در گانگلیون‌های حسی: تری‌ژمینال (HSV-1) و ساکرال (HSV-2)", "تکثیر سریع و سیتولیتیک در اپی‌تلیوم پوستی-مخاطی", "عود ناشی از تب، نور UV، استرس یا سرکوب ایمنی"]},
            {"header": "آلفا (VZV / HHV-3)", "color": "#1d6b60", "bullets": ["عفونت اولیه: آبله‌مرغان با وزیکول‌های ناهم‌زمان روی تنه", "نهفتگی در گانگلیون ریشهٔ پشتی نخاع و اعصاب مغزی", "عود: زونا (Herpes Zoster) در محدودهٔ یک درماتوم یک‌طرفه"]},
            {"header": "بتا (CMV و HHV-6/7)", "color": "#2b5c8f", "bullets": ["نهفتگی در مونوسیت‌ها، پیش‌سازهای میلوئیدی و لنفوسیت‌های T", "CMV: سلول‌های چشم جغد، عفونت مادرزادی و رتینیت در AIDS", "HHV-6: روزئولا اینفانتوم (تب بالا و سپس راش پس از قطع تب)"]},
            {"header": "گاما (EBV و HHV-8)", "color": "#5b528c", "bullets": ["نهفتگی در لنفوسیت‌های B (اتصال EBV به CD21) و سلول‌های اندوتلیال", "EBV: مونونوکلئوز عفونی، لنفوم بورکیت و کارسینوم نازوفارنکس", "HHV-8: عامل سارکوم کاپوزی در بیماران HIV و پیوند عضو"]},
        ],
    },
    "b19-erythroid-tropism.svg": {
        "title": "پاروویروس B19: تروپیسم اریتروئید و طیف بالینی",
        "subtitle": "کوچک‌ترین ویروس DNA انسانی (ssDNA بدون پوشش) با هدف قرار دادن پیش‌سازهای گلبول قرمز",
        "sequential": False,
        "cards": [
            {"header": "گیرنده و سلول هدف", "color": "#2f6b46", "bullets": ["اتصال اختصاصی به آنتی‌ژن P گروه خونی (گلوبوزید) روی اریتروبلاست‌ها", "وابستگی مطلق به سلول‌های در حال تقسیم سریع (فاز S)", "توقف گذرای خون‌سازی و افت شدید رتیکولوسیت‌ها"]},
            {"header": "میزبان با ایمنی سالم", "color": "#1d6b60", "bullets": ["کودکان: اریتم عفونی (بیماری پنجم) با نمای «گونهٔ سیلی‌خورده» و راش توری", "بزرگسالان: پلی‌آرترالژی و آرتریت متقارن شبیه روماتوئید", "راش و درگیری مفصلی ناشی از رسوب کمپلکس ایمنی است"]},
            {"header": "کم‌خونی همولیتیک", "color": "#8f4a3f", "bullets": ["بیماران سیکل‌سل، تالاسمی و اسفروسیتوز ارثی", "بروز بحران آپلازی گذرا (TAC) با افت خطرناک هموگلوبین", "در نقص ایمنی: آپلازی خالص مزمن سلول قرمز (PRCA)"]},
            {"header": "بارداری و جنین", "color": "#5b528c", "bullets": ["عبور از جفت و تخریب خون‌سازی کبدی جنین", "کم‌خونی شدید جنینی و نارسایی قلبی با برون‌ده بالا", "بروز هیدروپس فتالیس غیرایمنی و خطر مرگ جنین"]},
        ],
    },
    "coronavirus-ace2-cytokine.svg": {
        "title": "پاتوژنز SARS-CoV-2: از اتصال ACE2 تا طوفان سایتوکاینی و ARDS",
        "subtitle": "ورود وابسته به اسپایک می‌تواند به فاز بیش‌التهابی شدید و نارسایی تنفسی حاد بینجامد",
        "sequential": True,
        "cards": [
            {"header": "اتصال اسپایک به ACE2", "color": "#2f6b46", "bullets": ["اتصال RBD اسپایک به گیرندهٔ ACE2 روی پنوموسیت‌های تیپ II", "برش و فعال‌سازی اسپایک توسط پروتئاز میزبان TMPRSS2", "بزرگ‌ترین ژنوم RNA مثبت (~۳۰ kb) با آنزیم تصحیح خطا"]},
            {"header": "تکثیر شدید ویروسی", "color": "#1d6b60", "bullets": ["ترجمهٔ مستقیم پلی‌پروتئین‌های تکثیری در سیتوپلاسم", "تأخیر در پاسخ اینترفرون تیپ I و افزایش سریع بار ویروسی", "انتقال بسیار بالا حتی در دورهٔ پیش‌علامتی"]},
            {"header": "طوفان سایتوکاینی", "color": "#7d6a22", "bullets": ["فراخوانی گستردهٔ ماکروفاژها و نوتروفیل‌ها به آلوئول‌ها", "افزایش شدید IL-6، TNF-α و آسیب سد آلوئولی-مویرگی", "فعال‌شدن اندوتلیوم و ایجاد ریزترومبوز عروقی"]},
            {"header": "ARDS و پنجرهٔ درمان", "color": "#8f4a3f", "bullets": ["آسیب منتشر آلوئولی، هیپوکسمی شدید و نیاز به اکسیژن", "ضدویروس‌ها (پکسلووید، رمدسیویر): مؤثر در روزهای اول فاز ویروسی", "دگزامتازون و ضد IL-6: مؤثر در فاز بیش‌التهابی و هیپوکسمی"]},
        ],
    },
    "cchf-hyalomma-cycle.svg": {
        "title": "چرخهٔ انتقال تب خونریزی‌دهندهٔ کریمه-کنگو (CCHF)",
        "subtitle": "خانوادهٔ نایروویریده — زئونوز بومی مهم در ایران با ناقل کنهٔ هیالوما و تماس با خون دام",
        "sequential": True,
        "cards": [
            {"header": "مخزن کنهٔ هیالوما", "color": "#2f6b46", "bullets": ["کنهٔ سخت هیالوما هم ناقل اصلی و هم مخزن طبیعی ویروس است", "انتقال از تخم (Transovarial) و بین مراحل رشدی کنه", "فعالیت بیشتر در فصول گرم سال در مناطق دامداری"]},
            {"header": "تقویت‌کنندهٔ دامی", "color": "#7d6a22", "bullets": ["گوسفند، بز و گاو دچار ویرمی گذرا (~۱ هفته) بدون علامت می‌شوند", "خطر بسیار بالا هنگام ذبح غیربهداشتی یا له‌کردن کنه با دست برهنه", "نگهداری لاشه ۲۴ ساعت در ۴°C با کاهش pH ویروس را غیرفعال می‌کند"]},
            {"header": "ابتلای انسانی", "color": "#8f4a3f", "bullets": ["گزش کنه یا تماس پوستی/مخاطی با خون و ترشحات دام آلوده", "تب ناگهانی، میالژی، ترومبوسیتوپنی و فاز خونریزی‌دهنده", "مرگ‌ومیر بالا (۱۰ تا ۴۰٪) در صورت تأخیر در تشخیص و درمان"]},
            {"header": "کنترل بیمارستانی", "color": "#2b5c8f", "bullets": ["ایزولاسیون دقیق و تجهیزات حفاظت فردی برای جلوگیری از انتقال بیمارستانی", "تشخیص: RT-PCR در فاز حاد و ELISA (IgM/IgG) در مراحل بعدی", "درمان حمایتی فرآورده‌های خونی + ریباویرین زودهنگام"]},
        ],
    },
    "vhf-comparison-matrix.svg": {
        "title": "مقایسهٔ چهار گروه اصلی تب‌های خونریزی‌دهندهٔ ویروسی (VHF)",
        "subtitle": "ویروس‌های RNA پوشش‌دار عامل آسیب اندوتلیال، نشت پلاسما، ترومبوسیتوپنی و خونریزی",
        "sequential": False,
        "cards": [
            {"header": "فلاوی‌ویریده", "color": "#2f6b46", "bullets": ["دنگی و تب زرد — ناقل اصلی پشهٔ آئدس (Aedes aegypti)", "دنگی: عفونت دوم ← پدیدهٔ ADE ← شوک و خونریزی شدید", "تب زرد: یرقان، استفراغ سیاه، اجسام کانسیلمن؛ واکسن 17D"]},
            {"header": "بونیاویرالس", "color": "#7d6a22", "bullets": ["CCHF (نایروویریده): کنهٔ هیالوما و تماس با خون دام", "هانتاویروس: استنشاق ادرار/مدفوع جوندگان ← HFRS یا HPS", "تب درهٔ ریفت (فنوویریده): پشه و تماس با دام سقط‌کرده"]},
            {"header": "آرناویریده", "color": "#2b5c8f", "bullets": ["ویروس لاسا و LCMV با ژنوم دو‌قطعه Ambisense", "وجود ریبوزوم میزبان در ویریون ← نمای شنی در EM", "انتقال از ادرار موش Mastomys؛ عارضهٔ کری حسی-عصبی"]},
            {"header": "فیلوویریده", "color": "#8f4a3f", "bullets": ["ابولا و ماربورگ — ویروس‌های رشته‌ای RNA منفی", "مخزن طبیعی خفاش میوه‌خوار؛ انتقال مستقیم از مایعات بدن", "ایجاد DIC شدید و نارسایی چندارگانی با مرگ‌ومیر بالا"]},
        ],
    },
    "rabies-pep-categories.svg": {
        "title": "پروتکل سازمان جهانی بهداشت برای پیشگیری پس از تماس هاری (PEP)",
        "subtitle": "شست‌وشوی فوری ۱۵ دقیقه‌ای زخم همراه با واکسن و ایمونوگلوبولین (RIG) بر اساس ردهٔ تماس",
        "sequential": False,
        "cards": [
            {"header": "ردهٔ I (بدون خطر)", "color": "#2f6b46", "bullets": ["لمس یا غذا دادن به حیوان؛ لیسیدن پوست کاملاً سالم", "شست‌وشوی سادهٔ پوست با آب و صابون", "نیازی به واکسن هاری و ایمونوگلوبولین (RIG) نیست"]},
            {"header": "ردهٔ II (خطر متوسط)", "color": "#7d6a22", "bullets": ["گازگرفتگی سطحی یا خراش خفیف بدون خونریزی", "شست‌وشوی فوری ۱۵ دقیقه‌ای با آب و صابون فراوان و بتادین", "تزریق فوری نوبت‌های کامل واکسن هاری (بدون RIG در فرد سالم)"]},
            {"header": "ردهٔ III (خطر شدید)", "color": "#8f4a3f", "bullets": ["گزش عمیق/خونریزی‌دهنده، آلودگی مخاطی یا هرگونه تماس با خفاش", "شست‌وشوی فوری و کامل زخم؛ پرهیز از بخیهٔ اولیه در صورت امکان", "تزریق هم‌زمان واکسن هاری + ایمونوگلوبولین (RIG) در اطراف زخم"]},
            {"header": "قواعد کلیدی بالینی", "color": "#2b5c8f", "bullets": ["هرگز واکسن و RIG در یک سرنگ یا یک محل آناتومیک تزریق نشوند", "محل تزریق واکسن: عضلهٔ دلتوئید (هرگز عضلهٔ گلوتئال!)", "پس از بروز علائم بالینی هاری، بیماری تقریباً ۱۰۰٪ کشنده است"]},
        ],
    },
    "hiv-art-targets.svg": {
        "title": "چرخهٔ تکثیر HIV و نقاط اثر کلاس‌های دارویی ضدرتروویروسی (ART)",
        "subtitle": "درمان ترکیبی (HAART) هم‌زمان چند مرحلهٔ چرخه را مهار می‌کند تا مقاومت دارویی رخ ندهد",
        "sequential": True,
        "cards": [
            {"header": "ورود و ادغام غشا", "color": "#2f6b46", "bullets": ["اتصال gp120 به CD4 و کمک‌گیرنده (CCR5/CXCR4) و ادغام با gp41", "آنتاگونیست CCR5: ماراویروک (مهار سویه‌های R5)", "مهارکنندهٔ ادغام: انفوویرتید (مهار gp41)"]},
            {"header": "رونویسی معکوس (RT)", "color": "#1d6b60", "bullets": ["تبدیل RNA تک‌رشته‌ای HIV به DNA دورشته‌ای توسط RT", "NRTIها: تنوفوویر، امتری‌سیتابین، لامیوودین (خاتمه‌دهندهٔ زنجیره)", "NNRTIها: افاویرنز، ریلپیویرین (مهار آلوستریک غیررقابتی RT)"]},
            {"header": "ادغام در هسته (Integrase)", "color": "#2b5c8f", "bullets": ["ادغام DNA پروویروس HIV در کروموزوم سلول میزبان", "مهارکننده‌های اینتگراز (INSTI): دولوتگراویر، بیکتگراویر", "ستون خط اول درمان با سد مقاومتی بالا و افت سریع بار ویروسی"]},
            {"header": "بلوغ و پروتئاز", "color": "#8f4a3f", "bullets": ["برش پلی‌پروتئین‌های Gag-Pol توسط پروتئاز HIV برای بلوغ ویریون", "مهارکننده‌های پروتئاز (PI): داروناویر و آتازاناویر (با بوستر ریتوناویر)", "رژیم استاندارد خط اول: ۲ داروی NRTI + یک داروی INSTI"]},
        ],
    },
    "croup-airway.svg": {
        "title": "پاراآنفلوانزا و کروپ (لارنگوتراکئوبرونشیت حاد)",
        "subtitle": "التهاب و ادم ناحیهٔ ساب‌گلوتیک موجب تنگی راه هوایی فوقانی در کودکان می‌شود",
        "sequential": True,
        "cards": [
            {"header": "عفونت تنفس فوقانی", "color": "#2f6b46", "bullets": ["ویروس پاراآنفلوانزا (به‌ویژه تیپ ۱ و ۲) شایع‌ترین عامل است", "آغاز با آبریزش بینی، تب خفیف و علائم سرماخوردگی"]},
            {"header": "ادم ساب‌گلوتیک", "color": "#7d6a22", "bullets": ["التهاب حنجره و نای زیر تارهای صوتی (باریک‌ترین بخش راه هوایی کودک)", "ایجاد نمای کلاسیک «علامت مناره» (Steeple sign) در گرافی گردن"]},
            {"header": "تظاهرات بالینی", "color": "#8f4a3f", "bullets": ["سرفهٔ پارس‌مانند (Barking cough) و گرفتگی صدا", "استریدور دمی (به‌ویژه شب‌هنگام و هنگام گریه)"]},
            {"header": "درمان حمایتی", "color": "#2b5c8f", "bullets": ["آرام‌کردن کودک، اکسیژن و تجویز دگزامتازون (کاهش ادم)", "اپی‌نفرین نبولایزشده در موارد متوسط تا شدید"]},
        ],
    },
    "enterovirus-pathogenesis.svg": {
        "title": "پاتوژنز انتروویروس‌ها (پولیو، کوکساکی، اکو)",
        "subtitle": "مقاومت به اسید معده، تکثیر گوارشی، ویرمی و تروپیسم اندام هدف تعیین‌کنندهٔ سندرم بالینی است",
        "sequential": True,
        "cards": [
            {"header": "ورود دهانی و مقاومت", "color": "#2f6b46", "bullets": ["انتقال مدفوعی-دهانی؛ ویروس بدون پوشش و مقاوم به اسید معده", "عبور سالم از معده و تکثیر اولیه در اوروفارنکس و پلاک‌های پیر روده"]},
            {"header": "ویرمی اولیه و ثانویه", "color": "#1d6b60", "bullets": ["ورود به گره‌های لنفاوی و خون (ویرمی)", "در اغلب موارد عفونت بدون علامت یا تب‌دار خفیف باقی می‌ماند"]},
            {"header": "انتشار به اندام هدف", "color": "#7d6a22", "bullets": ["عبور به CNS (مننژ و شاخ قدامی نخاع)، میوکارد، پوست یا مخاط", "دفع طولانی ویروس در مدفوع حتی پس از بهبودی"]},
            {"header": "سندرم‌های بالینی", "color": "#8f4a3f", "bullets": ["پولیو: فلج شل حاد | اکو: مننژیت آسپتیک", "کوکساکی A: هرپانژینا و HFMD | کوکساکی B: میوکاردیت"]},
        ],
    },
    "herpes-diagnostics.svg": {
        "title": "تشخیص آزمایشگاهی عفونت‌های هرپس‌ویروسی",
        "subtitle": "انتخاب نمونه و روش تشخیصی بر اساس تظاهر بالینی (پوستی-مخاطی در برابر سیستمیک/CNS)",
        "sequential": False,
        "cards": [
            {"header": "ضایعهٔ پوستی-مخاطی", "color": "#2f6b46", "bullets": ["سواب از مایع یا قاعدهٔ وزیکول تازه (بهترین نمونه)", "PCR اختصاصی HSV/VZV (حساس‌ترین روش)", "اسمیر تزانک: سلول‌های غول‌پیکر چند‌هسته‌ای (غیرممیز HSV از VZV)"]},
            {"header": "درگیری CNS و نوزاد", "color": "#8f4a3f", "bullets": ["استاندارد طلایی آنسفالیت هرپسی: PCR مایع مغزی-نخاعی (CSF)", "در هرپس نوزادی: PCR خون، CSF و سواب‌های سطحی"]},
            {"header": "عفونت EBV", "color": "#2b5c8f", "bullets": ["تست مونواسپات (آنتی‌بادی هتروفیل مثبت) و لنفوسیت‌های آتیپیک", "پانل سرولوژی اختصاصی (VCA IgM/IgG و EBNA IgG)"]},
            {"header": "عفونت CMV", "color": "#5b528c", "bullets": ["Real-Time PCR کمی خون یا ادرار نوزاد (استاندارد طلایی)", "نمای هیستوپاتولوژی سلول‌های بزرگ با انکلوزیون «چشم جغد»"]},
        ],
    },
    "hiv-transmission.svg": {
        "title": "راه‌های انتقال HIV و مواردی که موجب انتقال نمی‌شوند",
        "subtitle": "انتقال HIV نیازمند تماس مستقیم با مایعات عفونی خاص بدن است",
        "sequential": False,
        "cards": [
            {"header": "تماس جنسی", "color": "#5b528c", "bullets": ["شایع‌ترین راه انتقال از طریق ترشحات تناسلی آلوده", "کاهش شدید خطر با روش‌های پیشگیری و PrEP", "درمان مؤثر با بار ویروسی غیرقابل‌تشخیص مانع انتقال جنسی است (U=U)"]},
            {"header": "تماس خونی", "color": "#8f4a3f", "bullets": ["استفادهٔ مشترک از سرنگ و وسایل تزریق آلوده", "فرآورده‌های خونی غربال‌نشده یا فرورفتن سوزن آلوده (Needlestick)", "غربالگری خون و وسایل استریل خطر را به حداقل می‌رساند"]},
            {"header": "انتقال مادر به کودک", "color": "#7d6a22", "bullets": ["در دوران بارداری، هنگام زایمان یا از طریق شیردهی", "درمان ضدرتروویروسی مادر (ART) خطر انتقال را به کمتر از ۱٪ می‌رساند", "پروفیلاکسی دارویی نوزاد پس از تولد ضروری است"]},
            {"header": "عدم انتقال", "color": "#1d6b60", "bullets": ["در آغوش گرفتن، دست دادن و تماس‌های عادی روزمره", "استفادهٔ مشترک از ظروف غذا، سرویس بهداشتی یا استخر", "گزش پشه و حشرات هیچ نقشی در انتقال HIV ندارد"]},
        ],
    },
    "influenza-antiviral-targets.svg": {
        "title": "اهداف داروهای ضدویروسی در چرخهٔ آنفلوانزا",
        "subtitle": "کلاس‌های مختلف دارویی مراحل متفاوتی از چرخهٔ تکثیر ویروس را مسدود می‌کنند",
        "sequential": False,
        "cards": [
            {"header": "مهار کانال M2", "color": "#7d6a22", "bullets": ["آمانتادین و ریمانتادین (مهار پوشش‌برداری در تیپ A)", "به‌علت مقاومت گستردهٔ سویه‌های در گردش دیگر توصیه نمی‌شوند", "بر آنفلوانزا تیپ B کاملاً بی‌اثر هستند"]},
            {"header": "مهار اندونوکلئاز", "color": "#2b5c8f", "bullets": ["بالوکسویر ماربوکسیل (تک‌دوز خوراکی)", "مهار مرحلهٔ Cap-snatching پلیمراز در هستهٔ سلول", "مؤثر بر هر دو تیپ آنفلوانزا A و B"]},
            {"header": "مهار نورآمینیداز (NA)", "color": "#2f6b46", "bullets": ["اوسلتامیویر (خوراکی)، زانامیویر (استنشاقی) و پرامیویر (وریدی)", "جلوگیری از برش اسید سیالیک و رهایش ویریون‌های جدید", "بیشترین اثربخشی در صورت شروع طی ۴۸ ساعت اول علائم"]},
            {"header": "نکات بالینی درمان", "color": "#8f4a3f", "bullets": ["اولویت درمان: بیماران بستری، باردار، سالمند و دارای بیماری زمینه‌ای", "واکسیناسیون سالانه همچنان مؤثرترین راه پیشگیری است"]},
        ],
    },
    "influenza-diagnosis.svg": {
        "title": "تشخیص آزمایشگاهی عفونت آنفلوانزا",
        "subtitle": "نمونه‌گیری تنفسی زودهنگام و انتخاب آزمون مناسب بر اساس شرایط بالینی",
        "sequential": True,
        "cards": [
            {"header": "انتخاب نمونه", "color": "#2f6b46", "bullets": ["سواب نازوفارنکس یا شست‌وشوی بینی در ۴ روز اول بیماری", "انتقال در محیط VTM با حفظ زنجیرهٔ سرد"]},
            {"header": "تست سریع آنتی‌ژن", "color": "#7d6a22", "bullets": ["پاسخ سریع (۱۵ دقیقه) در مطب و اورژانس", "ویژگی بالا اما حساسیت متوسط (منفی‌بودن عفونت را رد نمی‌کند)"]},
            {"header": "تشخیص مولکولی RT-PCR", "color": "#2b5c8f", "bullets": ["استاندارد طلایی با بالاترین حساسیت و ویژگی", "افتراق دقیق تیپ A و B و تعیین زیرتیپ‌های H1N1 / H3N2"]},
            {"header": "تفسیر و اقدام", "color": "#8f4a3f", "bullets": ["در بیماران پرخطر درمان ضدویروسی نباید منتظر جواب آزمایش بماند", "گزارش سویه‌های جدید برای به‌روزرسانی واکسن جهانی"]},
        ],
    },
    "influenza-vaccine-update.svg": {
        "title": "چرا واکسن آنفلوانزای فصلی هر سال به‌روزرسانی می‌شود؟",
        "subtitle": "تغییرات مستمر آنتی‌ژنی (دریفت) و پایش جهانی سویه‌های در گردش",
        "sequential": True,
        "cards": [
            {"header": "دریفت آنتی‌ژنی", "color": "#8f4a3f", "bullets": ["جهش‌های نقطه‌ای مداوم در ژن‌های HA و NA (نبود تصحیح خطا)", "کاهش تدریجی کارایی آنتی‌بادی‌های سال قبل"]},
            {"header": "پایش جهانی WHO", "color": "#2b5c8f", "bullets": ["جمع‌آوری و توالی‌یابی مداوم سویه‌های انسانی در نیمکرهٔ شمالی و جنوبی", "شناسایی سویه‌های غالب پیش‌رو پیش از فصل سرما"]},
            {"header": "انتخاب ترکیب واکسن", "color": "#1d6b60", "bullets": ["تعیین سویه‌های A (H1N1 و H3N2) و B برای فصل جدید", "تولید واکسن کشته‌شدهٔ تزریقی (IIV) یا زندهٔ استنشاقی (LAIV)"]},
            {"header": "واکسیناسیون سالانه", "color": "#2f6b46", "bullets": ["تزریق سالانه به‌ویژه برای کادر درمان، سالمندان، بارداران و بیماران مزمن", "کاهش شدید بستری، پنومونی و مرگ‌ومیر ناشی از آنفلوانزا"]},
        ],
    },
    "measles-care-prevention.svg": {
        "title": "مراقبت حمایتی و پیشگیری از سرخک",
        "subtitle": "درمان اختصاصی ضدویروسی ندارد؛ مراقبت حمایتی، ویتامین A و واکسیناسیون MMR محور اصلی هستند",
        "sequential": True,
        "cards": [
            {"header": "تشخیص و جداسازی", "color": "#8f4a3f", "bullets": ["سرایت‌پذیری بسیار بالا از راه ذرات هوابرد (Airborne)", "ایزولاسیون تنفسی بیمار و اطلاع‌رسانی به شبکهٔ بهداشت"]},
            {"header": "مراقبت حمایتی", "color": "#2b5c8f", "bullets": ["تأمین مایعات، تغذیه، کنترل تب و پایش عوارض", "درمان فوری عفونت‌های باکتریایی ثانویه (پنومونی، اوتیت)"]},
            {"header": "تجویز ویتامین A", "color": "#7d6a22", "bullets": ["دو دوز ویتامین A برای همهٔ کودکان مبتلا طبق توصیهٔ WHO", "کاهش چشمگیر مرگ‌ومیر و پیشگیری از آسیب قرنیه و نابینایی"]},
            {"header": "پیشگیری با واکسن MMR", "color": "#2f6b46", "bullets": ["دو دوز واکسن زندهٔ ضعیف‌شدهٔ MMR ایمنی طولانی‌مدت می‌دهد", "پوشش واکسیناسیون بالای ۹۵٪ برای ایمنی جمعی ضروری است"]},
        ],
    },
    "measles-rubella-compare.svg": {
        "title": "مقایسهٔ بالینی سرخک (Measles) در برابر سرخجه (Rubella)",
        "subtitle": "هر دو بثورات ماکولوپاپولار ایجاد می‌کنند اما شدت علائم و عوارض آن‌ها کاملاً متفاوت است",
        "sequential": False,
        "cards": [
            {"header": "سرخک (Measles / پارامیکسوویریده)", "color": "#8f4a3f", "bullets": ["تب بالا همراه با سه‌گانهٔ 3C (سرفه، آبریزش بینی، کونژنکتیویت)", "لکه‌های کوپلیک پاتوگنومونیک روی مخاط گونه پیش از راش", "راش ماکولوپاپولار شدید با شروع از صورت/خط مو و گسترش به پایین", "عوارض مهم: پنومونی (شایع‌ترین علت مرگ)، انسفالیت و SSPE دیررس"]},
            {"header": "سرخجه (Rubella / ماتوناویریده)", "color": "#1d6b60", "bullets": ["تب خفیف و علائم کوتاه‌مدت (سرخک سه‌روزه) بدون لکهٔ کوپلیک", "نشانهٔ شاخص: لنفادنوپاتی برجستهٔ پشت‌گوشی و پس‌سری", "راش ظریف‌تر و آرترالژی شایع در زنان بالغ", "خطر اصلی: سندرم سرخجهٔ مادرزادی (CRS: کری، کاتاراکت، PDA) در بارداری"]},
        ],
    },
    "mmr-vaccine.svg": {
        "title": "واکسن ترکیبی MMR (سرخک، اوریون، سرخجه)",
        "subtitle": "واکسن زندهٔ ضعیف‌شدهٔ سه‌گانه برای ایجاد ایمنی پایدار و پیشگیری از عوارض شدید",
        "sequential": True,
        "cards": [
            {"header": "ماهیت واکسن", "color": "#2f6b46", "bullets": ["حاوی سویه‌های زندهٔ ضعیف‌شدهٔ سرخک، اوریون و سرخجه (RA 27/3)", "القای هم‌زمان ایمنی هومورال و سلولی ماندگار"]},
            {"header": "برنامهٔ تزریق", "color": "#1d6b60", "bullets": ["تزریق دو نوبت در کودکی (۱۲ ماهگی و ۱۸ ماهگی در برنامهٔ کشوری)", "ایجاد مصونیت بالای ۹۵٪ پس از تکمیل دو دوز"]},
            {"header": "موارد منع مصرف", "color": "#8f4a3f", "bullets": ["ممنوع در دوران بارداری (پرهیز از بارداری تا ۱ ماه پس از تزریق)", "ممنوع در نقص ایمنی شدید سلولی یا مصرف داروهای سرکوب‌گر شدید"]},
            {"header": "اثر بهداشت عمومی", "color": "#2b5c8f", "bullets": ["پیشگیری از مرگ‌ومیر سرخک، ارکیت اوریون و سندرم سرخجهٔ مادرزادی", "ایمنی جمعی از نوزادان و بیماران پرخطر محافظت می‌کند"]},
        ],
    },
    "picornavirus-disease-map.svg": {
        "title": "سندرم‌های بالینی انتروویروس‌های مهم پزشکی",
        "subtitle": "اعضای مختلف جنس انتروویروس طیف گسترده‌ای از تظاهرات عصبی، قلبی و پوستی ایجاد می‌کنند",
        "sequential": False,
        "cards": [
            {"header": "پولیوویروس", "color": "#8f4a3f", "bullets": ["تخریب نورون‌های حرکتی شاخ قدامی نخاع", "فلج شل حاد نامتقارن بدون اختلال حسی", "پیشگیری مؤثر با واکسن‌های IPV و OPV"]},
            {"header": "کوکساکی گروه A", "color": "#2f6b46", "bullets": ["هرپانژینا (وزیکول‌های دردناک کام نرم و حلق)", "بیماری دست، پا و دهان (HFMD) در کودکان", "کونژنکتیویت هموراژیک حاد (سروتیپ A24)"]},
            {"header": "کوکساکی گروه B", "color": "#2b5c8f", "bullets": ["میوکاردیت و پریکاردیت ویروسی", "پلورودینی اپیدمیک (بیماری برنهولم با درد شدید قفسهٔ سینه)", "مننژیت آسپتیک و بیماری شدید نوزادی"]},
            {"header": "اکو و سایر EVها", "color": "#5b528c", "bullets": ["اکوویروس: شایع‌ترین علت مننژیت آسپتیک ویروسی", "انتروویروس ۷۰: کونژنکتیویت هموراژیک حاد", "انتروویروس ۷۱: HFMD همراه با خطر درگیری ساقهٔ مغز"]},
        ],
    },
    "picornavirus-family.svg": {
        "title": "گروه‌های مهم پزشکی در خانوادهٔ پیکورناویریده",
        "subtitle": "ویروس‌های بسیار کوچک، بدون پوشش و دارای ژنوم RNA تک‌رشته‌ای مثبت (+ssRNA)",
        "sequential": False,
        "cards": [
            {"header": "انتروویروس‌ها", "color": "#1d6b60", "bullets": ["مقاوم به اسید معده ← تکثیر در دستگاه گوارش", "پولیوویروس، کوکساکی A و B، اکوویروس و EV-70/71", "انتقال عمدتاً مدفوعی-دهانی"]},
            {"header": "راینوویروس‌ها", "color": "#2b5c8f", "bullets": ["شایع‌ترین عامل سرماخوردگی معمولی (>۱۰۰ سروتیپ)", "حساس به اسید (pH < 5) و دمای بهینهٔ ۳۳°C در بینی", "اتصال عمده به گیرندهٔ ICAM-1"]},
            {"header": "هپاتوویروس A", "color": "#7d6a22", "bullets": ["عامل هپاتیت A حاد (انتقال مدفوعی-دهانی)", "ذرهٔ بدون پوشش مقاوم در آب و غذا", "بدون فرم مزمن؛ قابل پیشگیری با واکسن کشته‌شده"]},
            {"header": "سایر جنس‌ها", "color": "#5b528c", "bullets": ["پاراکوویروس (Parechovirus): عفونت‌های گوارشی و CNS نوزادان", "آفتوویروس: عامل تب برفکی در دام‌ها", "تاکسونومی گونه‌ها به‌طور مستمر به‌روزرسانی می‌شود"]},
        ],
    },
    "pmx-family-comparison.svg": {
        "title": "مقایسهٔ بیماری‌های تنفسی مرتبط با پارامیکسو و پنوموویریده",
        "subtitle": "الگوی بالینی و سن بیمار به افتراق ویروس‌های اصلی این دو خانواده کمک می‌کند",
        "sequential": False,
        "cards": [
            {"header": "پاراآنفلوانزا", "color": "#2f6b46", "bullets": ["شایع‌ترین علت کروپ (لارنگوتراکئوبرونشیت) در کودکان", "سرفهٔ پارس‌مانند، استریدور و علامت مناره", "پروتئین سطحی HN و پروتئین ادغام F"]},
            {"header": "RSV (پنوموویریده)", "color": "#8f4a3f", "bullets": ["شایع‌ترین علت برونشیولیت و ویزینگ در شیرخواران", "پروتئین اتصالی G (فاقد H و N) + پروتئین F", "پیشگیری با نیرسویماب/پالیویزوماب و واکسن مادران"]},
            {"header": "سرخک (موربیلی‌ویروس)", "color": "#7d6a22", "bullets": ["سه‌گانهٔ 3C + لکه‌های کوپلیک + راش منتشر", "پنومونی و انسفالیت از عوارض خطرساز", "پروتئین اتصالی H (فاقد نورآمینیداز)"]},
            {"header": "متاپنومو و هنیپا", "color": "#2b5c8f", "bullets": ["HMPV: برونشیولیت و پنومونی مشابه RSV در کودکان و سالمندان", "نیپا و هندرا: مخزن خفاش میوه‌خوار ← انسفالیت و نارسایی تنفسی کشنده"]},
        ],
    },
    "polio-diagnosis.svg": {
        "title": "تشخیص آزمایشگاهی و مراقبت فلج شل حاد (پولیو)",
        "subtitle": "آزمایش دو نمونهٔ مدفوع محور اصلی تأیید آزمایشگاهی و پایش ریشه‌کنی پولیو است",
        "sequential": True,
        "cards": [
            {"header": "نمونه‌گیری مدفوع", "color": "#2f6b46", "bullets": ["جمع‌آوری دو نمونهٔ مدفوع به فاصلهٔ ۲۴ تا ۴۸ ساعت", "ایده‌آل در ۱۴ روز اول شروع فلج شل حاد (AFP)"]},
            {"header": "کشت و RT-PCR", "color": "#2b5c8f", "bullets": ["جداسازی ویروس روی رده‌های سلولی اختصاصی (RD و L20B)", "تأیید و تعیین تیپ با RT-PCR اختصاصی"]},
            {"header": "افتراق سویهٔ وحشی", "color": "#7d6a22", "bullets": ["افتراق پولیوی وحشی (WPV) از سویه‌های مشتق از واکسن (VDPV)", "توالی‌یابی ناحیهٔ VP1 برای ردیابی زنجیرهٔ انتقال"]},
            {"header": "گزارش‌دهی فوری", "color": "#8f4a3f", "bullets": ["اطلاع‌رسانی فوری به نظام مراقبت فلج شل حاد (AFP)", "انجام واکسیناسیون تکمیلی در صورت شناسایی مورد مثبت"]},
        ],
    },
    "polio-pathogenesis.svg": {
        "title": "پاتوژنز پولیوویروس: تهاجم عصبی و آسیب نورون حرکتی",
        "subtitle": "فلج شل نامتقارن در اثر تخریب نورون‌های حرکتی شاخ قدامی نخاع ایجاد می‌شود",
        "sequential": True,
        "cards": [
            {"header": "ورود و تکثیر گوارشی", "color": "#2f6b46", "bullets": ["ورود دهانی، اتصال به گیرندهٔ CD155 در حلق و پلاک‌های پیر", "در ۹۰ تا ۹۵٪ موارد عفونت کاملاً بدون علامت است"]},
            {"header": "ویرمی و عبور به CNS", "color": "#1d6b60", "bullets": ["انتشار خونی به سیستم عصبی مرکزی در کمتر از ۱٪ مبتلایان", "آنتی‌بادی خنثی‌کننده (واکسن) مانع ورود ویروس به CNS می‌شود"]},
            {"header": "تخریب شاخ قدامی", "color": "#8f4a3f", "bullets": ["تکثیر لیتیک در نورون‌های حرکتی شاخ قدامی نخاع و ساقهٔ مغز", "آسیب نورون حرکتی تحتانی بدون درگیری مسیرهای حسی"]},
            {"header": "تظاهر بالینی", "color": "#5b528c", "bullets": ["فلج شل حاد نامتقارن (اغلب اندام تحتانی) با کاهش رفلکس‌ها", "در فرم بولبار: خطر فلج عضلات تنفسی و بلع"]},
        ],
    },
    "polio-vaccines.svg": {
        "title": "مقایسهٔ واکسن‌های فلج اطفال: IPV (سالک) در برابر OPV (سابین)",
        "subtitle": "هر دو از فلج اطفال پیشگیری می‌کنند اما ایمنی مخاطی و پروفایل ایمنی آن‌ها متفاوت است",
        "sequential": False,
        "cards": [
            {"header": "واکسن تزریقی کشته‌شده (IPV / سالک)", "color": "#2b5c8f", "bullets": ["ویروس کاملاً غیرفعال (کشته‌شده با فرمالین) — تزریق عضلانی", "ایجاد IgG سرمی قوی و محافظت کامل از سیستم عصبی مرکزی", "کاملاً ایمن در نقص ایمنی؛ صفر درصد خطر فلج ناشی از واکسن (VAPP)", "القای IgA مخاطی روده محدودتر است (قطع انتقال کمتر از OPV)"]},
            {"header": "واکسن خوراکی زندهٔ ضعیف‌شده (OPV / سابین)", "color": "#2f6b46", "bullets": ["ویروس زندهٔ ضعیف‌شده — تجویز آسان خوراکی (قطره) و ارزان", "القای قوی هم IgG سرمی و هم IgA ترشحی روده ← قطع انتقال و ایمنی جمعی", "منع مصرف در نقص ایمنی شدید و افراد هم‌خانه با بیمار دچار نقص ایمنی", "خطر بسیار نادر بازگشت ویرولانس و ایجاد VAPP یا VDPV"]},
        ],
    },
    "rotavirus-dx-treatment.svg": {
        "title": "تشخیص و درمان گاستروانتریت روتاویروسی",
        "subtitle": "تشخیص سریع آنتی‌ژن در مدفوع و جایگزینی فوری مایعات (ORS) اساس مدیریت بالینی است",
        "sequential": True,
        "cards": [
            {"header": "ارزیابی دهیدراتاسیون", "color": "#8f4a3f", "bullets": ["اسهال آبکی فراوان، استفراغ و تب در شیرخواران و کودکان زیر ۵ سال", "بررسی سریع علائم کم‌آبی (تورگور پوست، اشک، برون‌ده ادرار)"]},
            {"header": "تشخیص آزمایشگاهی", "color": "#2b5c8f", "bullets": ["تست سریع آنتی‌ژن مدفوع (ELISA یا ایمونوکروماتوگرافی)", "RT-PCR جهت تعیین ژنوتیپ در مطالعات اپیدمیولوژیک"]},
            {"header": "درمان جایگزینی مایع", "color": "#2f6b46", "bullets": ["محلول او‌آر‌اس (ORS) خوراکی خط اول درمان است", "مایع‌درمانی وریدی در دهیدراتاسیون شدید یا استفراغ غیرقابل‌کنترل", "داروی ضدویروسی اختصاصی ندارد؛ آنتی‌بیوتیک بی‌اثر است"]},
            {"header": "پیشگیری با واکسن", "color": "#1d6b60", "bullets": ["واکسن‌های زندهٔ خوراکی (Rotarix و RotaTeq) در شیرخوارگی", "کاهش چشمگیر بستری و مرگ‌ومیر ناشی از اسهال شدید کودکان"]},
        ],
    },
    "rotavirus-transmission.svg": {
        "title": "انتقال مدفوعی-دهانی و پاتوژنز روتاویروس",
        "subtitle": "دفع بسیار بالای ویروس و پایداری محیطی، شیوع آن را در مهدکودک‌ها و شیرخواران آسان می‌کند",
        "sequential": True,
        "cards": [
            {"header": "دفع انبوه ویروس", "color": "#8f4a3f", "bullets": ["دفع تا ۱۰¹⁰ ذرهٔ ویروسی در هر گرم مدفوع کودک مبتلا", "کپسید سه‌لایه بدون پوشش مقاوم به اسید معده و ضدعفونی‌کننده‌ها"]},
            {"header": "انتقال محیطی", "color": "#7d6a22", "bullets": ["انتقال از راه دست‌های آلوده، اسباب‌بازی، سطوح و آب آلوده", "شیوع بیشتر در فصول سرد سال در مناطق معتدل"]},
            {"header": "تکثیر در انتروسیت", "color": "#2b5c8f", "bullets": ["تخریب انتروسیت‌های بالغ نوک پرزهای رودهٔ باریک ← سوءجذب", "پروتئین NSP4 (انتروتوکسین ویروسی) ← افزایش کلسیم و ترشح آب و کلر"]},
            {"header": "کنترل عفونت", "color": "#2f6b46", "bullets": ["شست‌وشوی دقیق دست‌ها با آب و صابون و ضدعفونی سطوح", "واکسیناسیون خوراکی نوزادان و تغذیه با شیر مادر"]},
        ],
    },
    "rubella-antibody-timeline.svg": {
        "title": "تفسیر پاسخ آنتی‌بادی (IgM، IgG و Avidity) در سرخجه",
        "subtitle": "زمان‌بندی دقیق نمونه‌گیری برای تشخیص عفونت حاد به‌ویژه در دوران بارداری حیاتی است",
        "sequential": True,
        "cards": [
            {"header": "فاز اولیه و راش", "color": "#8f4a3f", "bullets": ["آغاز ویرمی پیش از راش؛ امکان تشخیص RNA با RT-PCR", "آنتی‌بادی IgM هم‌زمان با راش یا چند روز بعد مثبت می‌شود"]},
            {"header": "اوج IgM اختصاصی", "color": "#7d6a22", "bullets": ["IgM طی ۱ تا ۲ هفته به اوج رسیده و تا چند هفته باقی می‌ماند", "مثبت‌شدن IgM نشانهٔ عفونت حاد است اما باید مثبت کاذب رد شود"]},
            {"header": "آزمون IgG Avidity", "color": "#2b5c8f", "bullets": ["Avidity پایین IgG ← تأیید عفونت اولیهٔ اخیر (خطر برای جنین)", "Avidity بالا IgG ← نشانهٔ عفونت قدیمی (>۳ ماه پیش)"]},
            {"header": "ایمنی پایدار IgG", "color": "#2f6b46", "bullets": ["IgG اختصاصی پس از عفونت یا واکسن MMR مادام‌العمر می‌ماند", "بررسی تیتر IgG پیش از بارداری برای پیشگیری از CRS ضروری است"]},
        ],
    },
    "vaccine-platforms.svg": {
        "title": "انواع پلتفرم‌های واکسن‌های ویروسی",
        "subtitle": "هر پلتفرم به شیوه‌ای متفاوت آنتی‌ژن ویروسی را برای القای ایمنی به سیستم ایمنی ارائه می‌دهد",
        "sequential": False,
        "cards": [
            {"header": "زندهٔ ضعیف‌شده", "color": "#2f6b46", "bullets": ["MMR، واریسلا، OPV، روتاویروس، تب زرد (17D)", "ایمنی بسیار قوی (هومورال + سلولی + مخاطی) با دوز کمتر", "منع مصرف در بارداری و نقص ایمنی شدید"]},
            {"header": "غیرفعال (کشته‌شده)", "color": "#2b5c8f", "bullets": ["IPV (سالک)، هاری، هپاتیت A، آنفلوانزای تزریقی", "کاملاً ایمن در نقص ایمنی و بارداری (بدون قابلیت تکثیر)", "نیازمند دوزهای یادآور و ادجوانت برای ایمنی پایدار"]},
            {"header": "زیرواحدی و نوترکیب", "color": "#1d6b60", "bullets": ["هپاتیت B (HBsAg نوترکیب) و HPV (ذرات شبه‌ویروس VLP از L1)", "ایمنی بالا با حداقل عوارض جانبی و بدون مادهٔ ژنتیکی ویروس"]},
            {"header": "mRNA و وکتور ویروسی", "color": "#5b528c", "bullets": ["واکسن‌های mRNA کووید ۱۹ (فایزر/مدرنا) و وکتور آدنوویروسی", "تولید سریع و القای هم‌زمان پاسخ آنتی‌بادی و لنفوسیت T"]},
        ],
    },
    "viral-specimen-selection.svg": {
        "title": "اصول انتخاب و ارسال نمونه در تشخیص آزمایشگاهی ویروس‌ها",
        "subtitle": "نمونه‌گیری از محل صحیح در زمان مناسب، دقت تشخیص آزمایشگاهی را تضمین می‌کند",
        "sequential": True,
        "cards": [
            {"header": "تطابق با اندام هدف", "color": "#2f6b46", "bullets": ["تنفسی: سواب نازوفارنکس | CNS: مایع مغزی-نخاعی (CSF)", "پوستی: مایع وزیکول تازه | گوارشی: نمونهٔ مدفوع"]},
            {"header": "زمان‌بندی طلایی", "color": "#7d6a22", "bullets": ["نمونه‌گیری در روزهای اول فاز حاد (حداکثر دفع ویروس)", "تأخیر در نمونه‌گیری شانس مثبت‌شدن PCR و کشت را کم می‌کند"]},
            {"header": "سواب و محیط VTM", "color": "#2b5c8f", "bullets": ["استفاده از سواب پلاستیکی (داکرون/نایلون) در محیط انتقال VTM", "پرهیز از سواب چوبی یا آلژینات کلسیم (مهارکنندهٔ PCR)"]},
            {"header": "زنجیرهٔ سرد", "color": "#8f4a3f", "bullets": ["ارسال سریع در دمای یخچال (۴°C) تا ۴۸ ساعت", "نگهداری بلندمدت در ۷۰− درجه (پرهیز از فریزر خانگی ۲۰− درجه!)"]},
        ],
    },
}


def main() -> None:
    FA_SVG_DIR.mkdir(parents=True, exist_ok=True)
    count = 0

    # 1. Two custom scientific kinetics graphs in Persian
    (FA_SVG_DIR / "serology-window-period.svg").write_text(build_serology_fa_svg(), encoding="utf-8")
    (FA_SVG_DIR / "hbv-acute-vs-chronic.svg").write_text(build_hbv_fa_svg(), encoding="utf-8")
    count += 2

    # 2. All 30 card-based diagrams in Persian RTL
    for fname, spec in FA_DIAGRAMS.items():
        svg = render_fa_card_svg(
            title=spec["title"],
            subtitle=spec["subtitle"],
            cards=spec["cards"],
            sequential=spec["sequential"],
        )
        (FA_SVG_DIR / fname).write_text(svg, encoding="utf-8")
        count += 1

    print(f"Generated {count} crisp Persian RTL supplemental SVGs in {FA_SVG_DIR}")


if __name__ == "__main__":
    main()
