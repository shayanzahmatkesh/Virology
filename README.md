# Medical Virology

A bilingual (Persian/English) study portal for medical virology, from virus structure and replication to the major virus families, viral hepatitis, HIV, and laboratory diagnosis. It follows the lectures of **Dr. Hadi Ghaffari**, Department of Microbiology, School of Medicine, Semnan University of Medical Sciences (SEMUMS).

**Live site:** https://shayanzahmatkesh.github.io/Virology/Dr_Hadi_Ghaffari/

**Offline copy:** [GitHub Releases](https://github.com/shayanzahmatkesh/Virology/releases) — or download the repository as a ZIP from GitHub (Code → Download ZIP), unzip it, and open `index.html` — or serve the folder locally (below). Flashcards, games, and the PDFs work without a connection; YouTube videos need one.

## What's inside

1. Virology Foundations I — Nature, Structure, Taxonomy & Replication
2. Virology Foundations II — Pathogenesis, Immunity, Diagnosis, Antivirals & Vaccines
3. Herpesviridae — HSV, VZV, EBV, CMV & HHV-6/7/8
4. Papillomaviruses & Polyomaviruses
5. Parvoviruses & Adenoviruses
6. Poxviruses: Smallpox, Vaccinia, Mpox & Molluscum
7. Influenza — Orthomyxoviridae, Antigenic Drift & Shift
8. Paramyxoviridae & Pneumoviridae — Measles, Mumps, Parainfluenza & RSV
9. Coronaviridae — SARS, MERS & COVID-19
10. Alphaviruses (Togaviridae) & Rubella Virus (Matonaviridae)
11. Arboviruses & Viral Hemorrhagic Fevers
12. Rhabdoviridae — Rabies
13. Viral Gastroenteritis, Rotavirus & Picornaviruses
14. Viral Hepatitis — HAV, HBV, HCV, HDV & HEV
15. Retroviruses & HIV/AIDS
16. Laboratory Diagnosis of Viral Infections

Across the 16 modules: **125 sections, 253 captioned figures, and 280 questions** with descriptive answer keys, an exam-eve summary at the end of every module, 32 curated YouTube videos, spaced-repetition flashcards (SM-2) built from every question and summary, a small games room, and an interactive mindmap.

## Print editions

In `exports/`:

- `virology_complete_guide_fa.pdf` — the full Persian guide with questions and answer keys
- `virology_handout_fa.pdf` — lessons and summaries only
- `virology_questions_fa.pdf` — question bank with answer keys
- `virology-ch01.pdf` … `virology-ch16.pdf` — one PDF per module, with its questions

The PDFs are typeset with the SEMUMS design studio: A4, clickable table of contents and bookmarks, studio cover, session covers, header, and footer.

## Running it locally

```bash
git clone https://github.com/shayanzahmatkesh/Virology.git
cd Virology/Dr_Hadi_Ghaffari
python -m http.server 8000
```

Then open `http://localhost:8000`. It is plain HTML, CSS, and JavaScript — no build step.

## Credits

- **Instructor:** Dr. Hadi Ghaffari
- **Authors:** Shayan Zahmatkesh and Setayesh Javidpour
- **Course notes channel:** [@semums_med59jozve](https://t.me/semums_med59jozve)

For educational use. Please credit the authors and instructor if you reuse any part of it.
