# AGENTS.md

## Scope
Static personal website of one student. Languages: kk, ru, en (all required). Pages: index, education, portfolio, contact.

## Rules
- No frameworks, no external CDNs, no trackers, no cookies. Only `localStorage["lang"]` may be stored.
- All visible text lives in `site/js/i18n.js`; every key must exist in kk, ru and en (test T05/T06 enforce this).
- Never publish phone, home address, grades, ID numbers or documents. Contact only via the form/mailto.
- Do not invent achievements, schools or subjects: leave "to be added" until the author confirms.
- Edit pages via `build_pages.py`, then run it.

## Commands
`python build_pages.py` · `python run_tests.py` · `python -m http.server 8000 -d site`

## Acceptance criteria
All 19 tests in `run_tests.py` pass; no horizontal scroll at 375/768/1280 px; one `h1` per page; UTF-8; Kazakh letters (ә ғ қ ң ө ұ ү һ і) render correctly.
