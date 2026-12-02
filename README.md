# Nurlan Olzhas — Personal Website (TSIS #01, Software Engineering)

Multilingual (Kazakh / Russian / English), responsive static website. Pure HTML + CSS + JavaScript, no frameworks, no build step, no external requests.

## Structure
- `site/` — the deployable website (upload the *contents* of this folder to InfinityFree `htdocs/`)
  - `index.html`, `education.html`, `portfolio.html`, `contact.html`
  - `css/style.css`, `js/app.js` (language switching, navigation, form validation), `js/i18n.js` (all text in KK/RU/EN)
- `build_pages.py` — generates the four HTML pages from one shared layout
- `run_tests.py` — automated test suite (Playwright + Microsoft Edge), writes screenshots to `docs/shots`
- `make_diagrams.py` — draws sitemap/wireframes/diagram images used in the report
- `docs/diagrams.md` — Mermaid source of the UML diagrams
- `AGENTS.md` — instructions for AI coding agents

## Commands
```
python build_pages.py          # regenerate HTML
python -m http.server 8000 -d site   # preview at http://localhost:8000
pip install playwright && python run_tests.py   # 19 automated tests
```

## Before launch (author checklist)
1. Fill in the real major and previous high school in `js/i18n.js` (`edu.majorV`, `edu.schoolV`), plus achievements/activities (`pf.iT`).
2. Set a public contact address in `js/app.js` (`CONTACT_EMAIL`) — do not publish phone/address.
3. Upload `site/` to InfinityFree and test over HTTPS.

## License
Own code, MIT License. No third-party libraries or assets are used.
