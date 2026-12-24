# MAT1001 · Calculus Ace

Study website for MAT1001 at CUHK-Shenzhen. English mathematical terminology with Russian explanations.

Live site: https://u1ya.github.io/course-library/courses/MAT1001/site/

- 48 sections, 159 original textbook statement frames (Definitions, Theorems, Corollaries and Rules), plus 71 explained theorem/rule cards.
- All 87 labelled statements in assigned theory ranges verified; supplemental epsilon–delta Definition from §2.3. See [coverage audit](STATEMENT-COVERAGE.md).
- 566 assigned homework items and 48 practice checks.
- Final 2025: original pages, worked solutions, and a timed exam mode.
- Finals 2022, 2023 and 2024: 42 main questions, all subparts and figures, original PDFs, independent timers, saved drafts and self-assessment. The supplied PDFs contain no official answer keys.
- Local progress, bookmarks, drafts, search, and progress JSON export/import.

## Run locally

Open `site/index.html`, or run `python -m http.server 8000 --directory site` and visit http://localhost:8000.

Rebuild the static site with `python source/build_site.py`. All required content is checked in. `source/shell.html` retains the original shell, KaTeX and embedded fonts. No external textbook paths or network access are needed to rebuild.

`site/assets/` contains source-page images, statement frames and exam fragments/PDFs. The app, course data and editable notes are under `source/`; editable Markdown exports and the coverage audit are in the repository root. No credentials or local browser progress are included.

Validation: `node source/verify-edition.cjs` (requires Playwright and Chrome; set `PLAYWRIGHT_MODULE` and `CHROME_PATH` if needed). Checks content, source coverage, image loading, routes, search, saved attempts, timers, self-assessment and mobile layouts.

Reference material: Thomas’ Calculus, 14th Edition in SI Units, and the supplied MAT1001 Finals 2022–2025. Textbook and exam material retain their original rights; no blanket software license is applied to third-party material.
