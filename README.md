# Medical Virology

A bilingual (Persian/English), module-based study portal for medical virology, based on the lectures of **Dr. Hadi Ghaffari**, Department of Microbiology, School of Medicine, Semnan University of Medical Sciences (SEMUMS).

**Live site:** https://shayanzahmatkesh.github.io/Virology/Dr_Hadi_Ghaffari/

The portal itself lives in the [`Dr_Hadi_Ghaffari/`](Dr_Hadi_Ghaffari/) folder.

## Contents

| | |
| --- | --- |
| Modules | 16 |
| Sections | 125, bilingual, with comparison tables and exam points |
| Questions | 280 multiple-choice questions with explanations (faculty and basic-science) |
| Figures | 253, including 32 redrawn vector diagrams |
| Mindmaps | One interactive mindmap per module, exportable as PNG, PDF, or Word (A4 landscape) |

Each module closes with an exam-eve summary. Mindmaps open in their own tab, with zoom, pan, and collapsible branches; on GitHub Pages the downloads use the pre-built files in `exports/mindmaps/`, so no server is needed. A print-ready complete guide is in `exports/virology_complete_guide_fa.pdf`.

The vector diagrams were redrawn rather than traced — replication cycle, prion conversion, herpes latency, parvovirus B19 tropism, coronavirus ACE2 pathogenesis, CCHF transmission, rabies post-exposure prophylaxis, acute vs. chronic hepatitis B serology, and HIV antiretroviral targets among them. Figure sources and attributions are listed in `Dr_Hadi_Ghaffari/منابع-شکل‌های-افزوده.md`.

## Running it locally

For reading, any static server works:

```bash
git clone https://github.com/shayanzahmatkesh/Virology.git
cd Virology/Dr_Hadi_Ghaffari
python -m http.server 8000
```

Open `http://localhost:8000`.

The optional Python server adds on-the-fly mindmap export:

```bash
pip install -r requirements.txt
python python/server.py
```

Other maintenance scripts live in `python/` (`fix_svgs.py`, `generate_mindmaps.py`, `validate_portal.py`), with `scripts/` and the `Makefile` wrapping the common tasks on Windows and Unix.

## Credits

- **Instructor:** Dr. Hadi Ghaffari
- **Authors:** Shayan Zahmatkesh, Setayesh Javidpour
- **Course notes channel:** [@semums_med59jozve](https://t.me/semums_med59jozve)

For educational use. Please credit the authors and instructor if you reuse any part of it.
