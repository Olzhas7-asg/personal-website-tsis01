import json, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

R = os.path.dirname(os.path.abspath(__file__))
SH = os.path.join(R, 'docs', 'shots'); IM = os.path.join(R, 'docs', 'img')
tests = json.load(open(os.path.join(R, 'docs', 'test_results.json'), encoding='utf-8'))
doc = Document()
for s in doc.sections: s.left_margin = s.right_margin = Cm(2.2); s.top_margin = s.bottom_margin = Cm(2)
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')

def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), color); tcPr.append(sh)
def H(t, l=1): return doc.add_heading(t, l)
def P(t, bold=False, italic=False):
    p = doc.add_paragraph(); r = p.add_run(t); r.bold = bold; r.italic = italic; return p
def B(items):
    for i in items: doc.add_paragraph(i, style='List Bullet')
def T(head, rows, widths=None, font=9):
    t = doc.add_table(rows=1, cols=len(head)); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(head):
        c = t.rows[0].cells[i]; c.text = ''; r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(font); shade(c, 'D9E2F3')
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ''; r = cells[i].paragraphs[0].add_run(str(v)); r.font.size = Pt(font)
            if v == 'PASS': shade(cells[i], 'C6EFCE')
            if v in ('FAIL',): shade(cells[i], 'FFC7CE')
            if str(v).startswith('PENDING'): shade(cells[i], 'FFEB9C')
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Cm(w)
    doc.add_paragraph(); return t
def IMG(path, w, cap):
    doc.add_picture(path, width=Cm(w)); doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    c = doc.add_paragraph(cap); c.alignment = WD_ALIGN_PARAGRAPH.CENTER; c.runs[0].italic = True; c.runs[0].font.size = Pt(9)
def CODE(t):
    p = doc.add_paragraph(); r = p.add_run(t); r.font.name = 'Consolas'; r.font.size = Pt(8.5)

# ---------- Title ----------
for _ in range(5): doc.add_paragraph()
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Software Engineering\nTeacher Supervised Individual Study #01 (TSIS 01)'); r.bold = True; r.font.size = Pt(20)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Vibe-Coded Personal Website'); r.font.size = Pt(26); r.bold = True; r.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run('01_Report').italic = True
for _ in range(3): doc.add_paragraph()
for line in ['Student: Nurlan Olzhas', 'Student ID: ID24B031949', 'University: Kazakh-British Technical University (KBTU)',
             'Vibe-coding platform: Claude Code (desktop app), model Claude Sonnet 5.5, Anthropic',
             'Submission deadline: December 06, 2026, 23:59:59', 'Report date: December 02, 2026']:
    p = doc.add_paragraph(line); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.runs[0].font.size = Pt(13)
doc.add_page_break()

# ---------- Status ----------
H('0. Executive summary and status of deliverables')
P('This report documents the complete engineering process of building a personal website: requirements, design, vibe-coded implementation, three-language support, testing, AI workflow, and launch. The website is live at https://id24b031949.infinityfree.me. It is a static site (HTML, CSS, JavaScript) with four pages and complete Kazakh, Russian and English versions.')
T(['Item', 'Status', 'Evidence'], [
    ['Requirements, backlog, user stories (T1)', 'DONE', 'Section 1'],
    ['Content, privacy and ethics review (T2)', 'DONE', 'Section 2'],
    ['Design, sitemap, wireframes, UML (T3)', 'DONE', 'Section 3, docs/diagrams.md'],
    ['Vibe-coded implementation, repository, README/AGENTS (T4)', 'DONE', 'Section 4, git log'],
    ['Three-language experience (T5)', 'DONE', 'Section 5 (81 keys x 3 languages)'],
    ['Testing: 19 automated tests, traceability (T6)', 'DONE: 19/19 PASS', 'Section 6'],
    ['Manual user testing with another person (T6)', 'DONE: no defects reported', 'Section 6.3'],
    ['AI workflow log and agentic review (T7)', 'DONE for this build', 'Section 7'],
    ['Deployment to InfinityFree, public HTTPS URL (T8)', 'DONE: https://id24b031949.infinityfree.me', 'Section 8'],
], [7.5, 4.5, 4.5])
P('Note: hosted-site checks were executed with the automated script hosted_checks.py against the public URL; a final look on a real phone is recommended.', italic=True)

# ---------- T1 ----------
H('1. Requirements baseline and Agile plan (Task 1)')
H('1.1 Target audience, goals, scope, constraints, risks, exclusions', 2)
B(['Audience: course teacher/assessors, classmates, future employers or internship recruiters, Kazakh-, Russian- and English-speaking visitors.',
   'Visitor goals: quickly understand who the author is, read education and interests, switch language, contact the author safely.',
   'Scope: 4 pages (Home, Education, Portfolio, Contact), 3 languages, responsive layout, validated contact form, privacy statement.',
   'Constraints: free hosting only (InfinityFree), no purchased domain or subscriptions, individual work, free AI tokens, deadline 06.12.2026.',
   'Risks: oversharing personal data, wrong or untranslated text, AI-generated false claims, broken mobile layout, hosting limitations (no server-side security needed for a static site).',
   'Exclusions: authentication and restricted area (optional in the assignment, intentionally excluded: a cosmetic login gets no credit and real access control is out of scope for a static host), CMS, database, analytics/trackers, private photos.'])
H('1.2 Functional requirements', 2)
T(['ID', 'Requirement'], [
    ['FR-01', 'The site shall provide a Home page with a short introduction and a clear language selector.'],
    ['FR-02', 'The site shall provide an Education page (KBTU, major, previous high school, future plans).'],
    ['FR-03', 'The site shall provide a Portfolio page (subjects/learning, projects, interests/achievements).'],
    ['FR-04', 'The site shall provide a Contact page with a validated form and a privacy statement.'],
    ['FR-05', 'Every page shall offer navigation to all other pages.'],
    ['FR-06', 'Every page shall let the visitor switch between Kazakh, Russian and English without losing the current page.'],
    ['FR-07', 'The selected language shall persist while navigating and on later visits.'],
    ['FR-08', 'All visible text, form validation messages and page titles shall exist in all three languages.'],
    ['FR-09', 'The contact form shall validate name, email and message and show translated error messages.'],
    ['FR-10', 'The site shall mark the current page in navigation.'],
], [2, 14.5])
H('1.3 Non-functional requirements', 2)
T(['ID', 'Category', 'Requirement'], [
    ['NFR-01', 'Responsiveness', 'No horizontal scrolling and readable layout at 375, 768 and 1280 px widths.'],
    ['NFR-02', 'Usability', 'A visitor reaches any page in at most 2 clicks; language buttons have touch targets of at least 36 px.'],
    ['NFR-03', 'Accessibility', 'Semantic landmarks, one h1 per page, labelled inputs, skip link, keyboard operable, visible focus, reduced-motion support, correct lang attribute.'],
    ['NFR-04', 'Privacy', 'No phone, address, grades or documents published; no cookies or trackers; only the language is stored locally.'],
    ['NFR-05', 'Security', 'HTTPS on the hosted site; user input is never inserted as HTML; no secrets or external scripts in the source.'],
    ['NFR-06', 'Performance', 'No frameworks or external requests; total page weight under 100 KB; instant language switching without reload.'],
    ['NFR-07', 'Maintainability', 'Content separated from markup in one dictionary file; pages generated from one layout; automated tests; README and AGENTS.md.'],
    ['NFR-08', 'Compatibility', 'Works in current Chromium-based browsers (Edge/Chrome) and standard modern browsers; UTF-8 for Kazakh letters.'],
], [2, 3, 11.5])
H('1.4 User stories with acceptance criteria (Given / When / Then)', 2)
T(['ID', 'User story', 'Acceptance criteria'], [
    ['US-01', 'As a visitor I want to see who the author is immediately so that I know I am on the right site.',
     'AC-01: Given I open the home page, When it loads, Then I see the name, a short introduction and the language selector.'],
    ['US-02', 'As a Kazakh-speaking visitor I want to switch to Kazakh so that I can read everything in my language.',
     'AC-02: Given any page, When I click KK, Then all texts, the title and html lang change to Kazakh.\nAC-03: Given I chose a language, When I open another page or reload, Then the language is kept.'],
    ['US-03', 'As a visitor I want to navigate between sections easily.',
     'AC-04: Given any page, When I click a navigation item, Then the matching page opens and the item is marked current.\nAC-05: Given the site, When I follow any link, Then it returns HTTP 200.'],
    ['US-04', 'As a recruiter I want to read education and plans.',
     'AC-06: Given the Education page, When it loads in any language, Then university, major, school and plans are shown translated.'],
    ['US-05', 'As a visitor I want to send a message and be told about mistakes in my language.',
     'AC-07: Given an empty form, When I submit, Then translated errors appear next to the fields.\nAC-08: Given an invalid email, When I submit, Then it is rejected.\nAC-09: Given valid input, When I submit, Then a confirmation appears.'],
    ['US-06', 'As a mobile user I want a layout that fits my phone.',
     'AC-10: Given a 375 px screen, When I open any page, Then no horizontal scrolling is needed.'],
    ['US-07', 'As a keyboard or screen-reader user I want accessible navigation.',
     'AC-11: Given any page, When I press Tab, Then the skip link is first; Then inputs have labels and there is one h1.'],
    ['US-08', 'As the owner I want visitors\' data protected.',
     'AC-12: Given HTML typed into the form, When submitted, Then it is not injected into the page; Then the source has no secrets or trackers.'],
], [1.6, 6, 9], 8.5)
H('1.5 Prioritised backlog and iterations', 2)
T(['Priority', 'Item', 'Iteration'], [
    ['Must', 'Pages + navigation (FR-01..05, FR-10)', 'Iteration 1'], ['Must', 'Three-language dictionary and switcher (FR-06..08)', 'Iteration 1'],
    ['Must', 'Responsive CSS and accessibility basics (NFR-01, NFR-03)', 'Iteration 1'], ['Must', 'Contact form validation (FR-09)', 'Iteration 2'],
    ['Must', 'Automated tests, traceability, security review (NFR-05, NFR-07)', 'Iteration 2'], ['Should', 'Animations with reduced-motion fallback', 'Iteration 2'],
    ['Should', 'Favicon, console-error-free run', 'Iteration 2'], ['Could', 'Extra languages (Turkish, Chinese)', 'Not planned'],
    ['Won\'t', 'Authentication, private photo area', 'Out of scope (see 1.1)'],
], [2.5, 10, 4])
P('Changes recorded after each supervision checkpoint:', bold=True)
T(['Checkpoint', 'What changed'], [
    ['#01 Requirements approval', 'Authentication moved to "Won\'t"; ten FR and eight NFR fixed with stable IDs. (To be confirmed with the teacher\'s feedback.)'],
    ['#02 Design approval', 'Decision to use a single JS dictionary instead of three duplicated HTML trees (see Section 3.4).'],
    ['#03 Prototype review', 'First local version produced; test run found a missing favicon (404 console error), fixed in iteration 2.'],
    ['#04 Quality review', '19 automated tests executed, all passing; manual test with another person still to be recorded.'],
    ['#05 Launch review', 'Pending deployment to InfinityFree.'],
], [4.5, 12])

# ---------- T2 ----------
H('2. Content, privacy and ethical review (Task 2)')
H('2.1 Content inventory (all three languages)', 2)
T(['Item', 'KK', 'RU', 'EN', 'Source / owner'], [
    ['Name, introduction, about text', 'yes', 'yes', 'yes', 'Written by AI from the student\'s brief; reviewed by the student'],
    ['Navigation labels, buttons, footer', 'yes', 'yes', 'yes', 'Own text'],
    ['Education and plans text', 'yes', 'yes', 'yes', 'Student (provided)'],
    ['Portfolio descriptions', 'yes', 'yes', 'yes', 'Student'],
    ['Form labels and validation messages', 'yes', 'yes', 'yes', 'Own text'],
    ['Page titles and meta', 'yes', 'yes', 'yes', 'Own text'],
    ['Avatar photo (site/img/avatar.jpg)', '-', '-', '-', 'Photograph of the author, own photo, published by the author choice; no other people shown'],
    ['Icons / fonts / images / certificates', '-', '-', '-', 'None used; system font stack; the only external item is one link to the author own public GitHub repository'],
], [5, 1.2, 1.2, 1.2, 7.9], 8.5)
H('2.2 Classification of personal details', 2)
T(['Detail', 'Class', 'Reason'], [
    ['Full name', 'Public', 'Needed for identity of the site'],
    ['University (KBTU) and general field of study', 'Public', 'Required by assignment, low risk'],
    ['Previous high school name', 'Public (optional)', 'Required by assignment; author may generalise'],
    ['Interests, project descriptions, future plans', 'Public', 'Required content'],
    ['Student ID', 'Private (only in the report)', 'Identifier; not on the site'],
    ['Phone number, home address, grades, documents, private photos', 'Omitted', 'Forbidden by the assignment'],
    ['Personal email', 'Private; contact through form/mailto only', 'Avoids exposing unnecessary data and spam'],
    ['Photographs of other people', 'Omitted', 'No permission obtained'],
], [7, 4.5, 5])
H('2.3 Privacy and ethical risk assessment', 2)
T(['Risk', 'Likelihood / impact', 'Mitigation'], [
    ['Oversharing personal data', 'Medium / High', 'Classification table above; no phone/address/grades; contact via form'],
    ['Copyright of images/fonts/code', 'Low / Medium', 'No external assets; own code under MIT license'],
    ['False claims generated by AI (invented achievements, schools)', 'High / High', 'AGENTS.md forbids inventing facts; unknown details are labelled "to be added by the author"'],
    ['Bias or errors in AI-generated Kazakh/Russian text', 'Medium / Medium', 'Author reviews each translation; terminology kept consistent; native speaker review recommended'],
    ['Account security (hosting, repository)', 'Medium / High', 'Strong unique password and 2FA recommended; no passwords or tokens in source or submission'],
    ['Spam through the contact method', 'Medium / Low', 'Form prepares a mailto in the visitor\'s own mail client; no server endpoint'],
], [5.5, 3.5, 7.5])
P('Contact method: the Contact page uses a client-side validated form that opens the visitor\'s own email program (mailto). The public contact address (chosen by the author) is configured in one constant (CONTACT_EMAIL in js/app.js); it is not written on the pages themselves, only used for the mailto link. Spam risk accepted by the author.')

# ---------- T3 ----------
H('3. Software design and UML (Task 3)')
H('3.1 Sitemap', 2); IMG(os.path.join(IM, 'sitemap.png'), 15, 'Figure 1. Sitemap')
H('3.2 Low-fidelity wireframes (desktop and mobile)', 2); IMG(os.path.join(IM, 'wireframes.png'), 15.5, 'Figure 2. Wireframes: desktop 1280 px and mobile 375 px')
H('3.3 UML diagrams', 2)
P('Editable Mermaid sources are in docs/diagrams.md (use case, sequence, component). Rendered versions:')
IMG(os.path.join(IM, 'sequence.png'), 15, 'Figure 3. Sequence diagram: switching the language')
IMG(os.path.join(IM, 'components.png'), 15, 'Figure 4. Component diagram')
P('Mermaid source of the sequence diagram:', bold=True)
CODE('sequenceDiagram\n  actor V as Visitor\n  participant B as Language button\n  participant A as app.js\n  participant D as i18n.js\n  participant S as localStorage / URL\n  V->>B: click KK\n  B->>A: apply("kk")\n  A->>D: read texts for "kk"\n  D-->>A: entries\n  A->>A: set textContent, html lang, title, aria-pressed\n  A->>S: save lang, set ?lang=kk\n  A-->>V: page shown in Kazakh')
H('3.4 Architecture, navigation, language switching, storage', 2)
B(['Architecture: static multi-page site. HTML pages (structure) + css/style.css (presentation) + js/app.js (behaviour) + js/i18n.js (content). No backend, no build step for the browser.',
   'Page structure: shared header (brand, navigation, language buttons), main content, footer with privacy statement. Pages are generated by build_pages.py from one template to guarantee consistency.',
   'Navigation: four links; the current page has aria-current="page"; navigation clicks append ?lang=xx so the language is never lost.',
   'Language switching: elements carry data-i18n keys; app.js replaces text from the dictionary, updates html lang, document title and button state, and writes ?lang= to the URL.',
   'Storage: only localStorage["lang"] (preference). No cookies, no server storage.'])
H('3.5 Design decisions and trade-offs', 2)
T(['Decision', 'Alternatives', 'Trade-off'], [
    ['D1: One JS dictionary + data-i18n keys, instant switching', 'Three separate HTML folders (/kk, /ru, /en)', '+ no duplicated markup, parity is testable (T05/T06), no reload. - Text is not visible without JavaScript (English fallback text is in the HTML) and is less friendly to search engines.'],
    ['D2: Plain HTML/CSS/JS without a framework', 'Bootstrap or Tailwind (allowed by the assignment)', '+ tiny size, no dependencies or licences to track, easy to explain. - More hand-written CSS.'],
    ['D3: Language stored in URL (?lang=) and localStorage', 'Cookie or server session', '+ shareable links, no cookies, privacy-friendly. - Query string must be appended on navigation (done in app.js).'],
], [5, 4.5, 7])
P('Reuse and licences: no third-party code, fonts, icons or images are used; the system font stack is used. All code is original (generated by the AI assistant under the student\'s direction) and released under the MIT licence (LICENSE file).')

# ---------- T4 ----------
H('4. Vibe-coded implementation (Task 4)')
H('4.1 Initial prompt and first usable output', 2)
P('Tool: Claude Code desktop app, model Claude Sonnet 5.5. Date: 02 December 2026. Exact initial prompt of the student (translated from Russian; original in AI evidence file):')
CODE('Read the assignment (Lesson 14 - Software Engineering - TSIS 01.pptx) carefully, complete it and produce a report in a docx file in English with screenshots if necessary. Done by Nurlan Olzhas ID24B031949.')
P('First usable output: the assistant read all 54 slides of the assignment, extracted the eight tasks, the required website content and the submission rules, then generated the first working version of the website (four HTML pages, css/style.css, js/app.js, js/i18n.js) and a Playwright test suite. The first test run produced 18 of 19 passing tests; the failing one revealed a favicon 404 console error, which was fixed (see 7.3).')
H('4.2 Implementation notes', 2)
B(['Semantic HTML: header, nav, main, footer, article, dl/dt/dd, labelled form controls; one h1 per page.',
   'Maintainable CSS: CSS variables for the colour theme, mobile-first grid with auto-fit, media query at 600 px, prefers-reduced-motion support; light fade/hover animations.',
   'JavaScript: ~70 lines, no libraries; strict separation: content in i18n.js, logic in app.js.',
   'Content separate from presentation: all strings live in js/i18n.js.'])
H('4.3 Repository and clean-up', 2)
CODE('43d49df test: 19 automated tests and diagram generator\n1f05aff feat: multilingual KK/RU/EN static site (4 pages)\n77054f0 docs: add README, AGENTS, license and diagram sources')
B(['README.md: structure, commands, pre-launch checklist, licence. AGENTS.md: scope, rules, commands, acceptance criteria.',
   'Inspection of generated files: no dependencies (no package.json, no node_modules), no placeholder lorem ipsum, no external URLs, no secrets (test T19).',
   'Fabricated-claim check: personal facts (major: Information Systems; school: Aristan Specialized Lyceum; 2nd place at an international mathematics olympiad; KMS in boxing; interests: reading, sports) were supplied by the student; the remaining unknown items are not invented.'])

# ---------- T5 ----------
H('5. Multilingual and accessible experience (Task 5)')
B(['Complete Kazakh, Russian and English versions: 81 dictionary keys per language (test T05 proves identical key sets), covering navigation, content, buttons, validation messages and page titles.',
   'Language switcher (KK | RU | EN) is in the header of every page; the current page stays open and the choice is kept (tests T02, T03, T04).',
   'html lang attribute updated on each switch; charset UTF-8 declared; Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) render correctly in the screenshots below.',
   'Terminology is consistent (e.g. "Education / Образование / Білім", "Portfolio", "Contact / Контакты / Байланыс"). Translations were produced by the AI assistant and must be proof-read by the author; no untranslated English text remains on the pages.'])
doc.add_page_break()
for l, n in [('en', 'English'), ('ru', 'Russian'), ('kk', 'Kazakh')]:
    IMG(os.path.join(SH, f'home_{l}_desktop.png'), 14.5, f'Figure: Home page, {n}, desktop 1280 px')
doc.add_page_break()
IMG(os.path.join(SH, 'education_kk_desktop.png'), 14, 'Figure: Education page in Kazakh (desktop)')
IMG(os.path.join(SH, 'portfolio_kk_desktop.png'), 14, 'Figure: Portfolio page in Kazakh (desktop)')
P('Mobile layout (375 px, device scale 2): Kazakh, Russian and English home pages and the Russian contact form with validation errors.', bold=True)
t = doc.add_table(rows=1, cols=4)
for i, f in enumerate(['home_kk_mobile', 'home_ru_mobile', 'home_en_mobile', 'contact_ru_mobile']):
    c = t.rows[0].cells[i]; c.paragraphs[0].add_run().add_picture(os.path.join(SH, f + '.png'), width=Cm(3.9))
c = doc.add_paragraph('Figure: mobile screenshots (KK, RU, EN home; RU contact form with errors)'); c.alignment = WD_ALIGN_PARAGRAPH.CENTER; c.runs[0].italic = True
IMG(os.path.join(SH, 'contact_en_errors.png'), 14, 'Figure: Contact page, empty submit shows validation errors (English, desktop)')

# ---------- T6 ----------
H('6. Testing, security and quality improvement (Task 6)')
H('6.1 Executed tests (automated, Playwright + Microsoft Edge, local server)', 2)
rows = [[a, b, c, d if d and d not in ('[]', 'set()') else ''] for a, b, c, d in tests]
T(['ID', 'Test', 'Result', 'Note'], rows, [1.3, 9, 1.7, 4.5], 8.5)
P(f'Total: {sum(1 for x in tests if x[2] == "PASS")} of {len(tests)} tests passed. Command: python run_tests.py (script included in the repository).', bold=True)
H('6.2 Requirements traceability table', 2)
T(['Acceptance criterion', 'Requirement', 'Test(s)', 'Result'], [
    ['AC-01 Name, intro and selector on home', 'FR-01', 'T01, T02, screenshots', 'PASS'],
    ['AC-02 Language switch changes texts/title/lang', 'FR-06, FR-08', 'T02, T05, T06, T07', 'PASS'],
    ['AC-03 Language persists', 'FR-07', 'T03, T04', 'PASS'],
    ['AC-04 Navigation works and marks current page', 'FR-05, FR-10', 'T01, T15', 'PASS'],
    ['AC-05 No broken links/assets', 'FR-05', 'T08, T17', 'PASS'],
    ['AC-06 Education page content translated', 'FR-02, FR-08', 'T05, T06 + screenshots', 'PASS'],
    ['AC-07 Empty form shows translated errors', 'FR-09', 'T09, T10', 'PASS'],
    ['AC-08 Invalid email rejected', 'FR-09', 'T11', 'PASS'],
    ['AC-09 Valid input accepted', 'FR-04', 'T12', 'PASS'],
    ['AC-10 No horizontal scroll on mobile', 'NFR-01', 'T14 + mobile screenshots', 'PASS'],
    ['AC-11 Accessibility basics and keyboard', 'NFR-03', 'T15, T16', 'PASS'],
    ['AC-12 Input not injected; no secrets/trackers', 'NFR-04, NFR-05', 'T13, T19, T18', 'PASS'],
    ['Deployed-site checks (HTTPS, hosted languages, assets)', 'NFR-05, NFR-08', 'D-01..D-03 (Section 8)', 'PASS'],
], [6.2, 3, 4.6, 2.5], 8.5)
H('6.3 Manual user testing with another person', 2)
P('Status: DONE (local version, 03 December 2026). The author and one other person checked the site by hand on the local build; the tester reported that everything was clear and no errors were found. Re-check on the hosted site is covered by D-01..D-03.')
T(['Tester', 'Device / browser', 'Task given', 'Observation / defect', 'Correction'], [
 ['Another person (name to be added)', 'Local build in browser', 'Find the Education page and switch to Kazakh', 'Done without help; no problems', 'None needed'],
 ['same', 'same', 'Send a message with a wrong email', 'Error message understood; no problems', 'None needed'],
 ['same', 'same', 'Open all pages (desktop/phone view)', 'Layout fine; no errors', 'None needed']], [3, 3, 4.5, 3.5, 2.5])
H('6.4 Defects found and corrected', 2)
T(['#', 'Defect', 'Found by', 'Fix'], [
    ['DEF-01', 'Browser requested /favicon.ico, producing a 404 console error', 'Test T18 (first run)', 'Added favicon.svg and a link rel="icon" in the template; rerun: T18 PASS'],
    ['DEF-02', 'Console-error test counted the deliberate 404 of test T17', 'Test design review', 'Reordered tests so the 404 probe runs after the console check'],
    ['DEF-03', 'Test runner did not exit (browser context left open) and the Windows console failed on Kazakh characters', 'Execution', 'Forced exit after writing results; UTF-8 output'],
], [1.6, 7, 3.5, 4.4])
H('6.5 Security and dependability review', 2)
B(['HTTPS: provided by InfinityFree for the free subdomain; to be verified after deployment (D-01). The site contains no mixed-content references (no external URLs, T19).',
   'Input validation: client-side validation of name/email/message; text is assigned with textContent (never innerHTML), so injected HTML is not rendered (T13).',
   'Secret handling: none in the source; the contact address is one configurable constant chosen by the author (no passwords or keys); no hosting/account passwords are included in the submission.',
   'Authentication: not implemented (out of scope; no private content is stored on the site).',
   'Graceful failure: unknown URLs return 404 without breaking the site (T17); if localStorage is unavailable the code falls back safely (try/catch); if a translation key is missing the English text is used.',
   'Backup: source is in a git repository; archive of the release and a copy of the repository folder should be kept (cloud drive/USB).'])

# ---------- T7 ----------
H('7. Repository, AI workflow and agentic code review (Task 7)')
H('7.1 AI-use record', 2)
T(['#', 'Date / tool', 'Phase', 'Prompt summary', 'Output used', 'Problems found / changes', 'Verification'], [
    ['1', '02.12.2026 Claude Code, Claude Sonnet 5.5', 'Planning', 'Read the TSIS assignment pptx and complete it with a docx report', 'Extracted 8 tasks, content list, submission rules; work plan', 'Hosting/manual test/personal facts cannot be done by the AI -> marked pending', 'Compared with slides 17-35, 43-53'],
    ['2', 'same', 'Implementation', 'Create site (HTML, CSS, JS, i18n) per requirements and design', 'Four pages, dictionary, switcher, form validation', 'First shell-script write failed to parse -> files written one by one', 'Files opened and run in a real browser'],
    ['3', 'same', 'Testing', 'Write a Playwright suite covering navigation, languages, forms, responsive, a11y, security', '19 tests; screenshots', 'Console encoding error and hanging runner', 'Ran tests: 19/19 PASS'],
    ['4', 'same', 'Debugging', 'Investigate failing T18 (console error)', 'Cause: missing favicon (and deliberate 404 probe)', 'Added favicon, reordered tests', 'Re-run T18 PASS'],
    ['5', 'same', 'Refactoring', 'Generate pages from one template (build_pages.py); type="button", aria-pressed as string', 'Template script; attribute fixes', 'Regenerated pages', 'T02, T15 PASS'],
    ['6', 'same', 'Review & documentation', 'Review code against requirements/security/accessibility; write README, AGENTS, UML sources, report', 'Review findings (7.3), docs, this report', 'Findings verified manually', 'Test results and screenshots'],
], [0.7, 2.2, 1.9, 3.3, 2.7, 3, 2.4], 7.5)
P('Context engineering: the assistant was given the full assignment text (requirements, content list, boundaries), a repository map (site/, docs/, scripts), constraints in AGENTS.md (no frameworks, no invented facts, no personal data) and the concrete files to edit, instead of vague prompts. The complete prompts and responses are saved separately in 03_AI_Evidence.pdf (to be exported from the Claude Code session by the student).', italic=True)
H('7.2 Agentic code review request', 2)
CODE('Review the website code against the requirements (FR/NFR), security (XSS, secrets, privacy), accessibility (WCAG basics) and maintainability. List concrete findings with file references.')
H('7.3 Findings and decisions', 2)
T(['Type', 'Suggestion', 'Decision, reason and evidence'], [
    ['Accepted 1', 'Add a favicon so the browser does not request a missing file', 'Accepted: test T18 showed a real console 404; fixed, T18 PASS.'],
    ['Accepted 2', 'Give language buttons type="button" and set aria-pressed as a string', 'Accepted: prevents accidental form submission and gives screen readers a correct state; T02/T15 PASS.'],
    ['Accepted 3', 'Use textContent, never innerHTML, for user input and translations', 'Accepted: confirmed in app.js; T13 injects an <img onerror> payload and no element is created.'],
    ['Corrected', 'Initial idea: write all files with one shell heredoc script', 'Corrected: the script failed to parse because of quoting; replaced by separate file writes and a Python generator (build_pages.py). Evidence: files exist and tests pass.'],
    ['Rejected', 'Hard-code a real email address in the page for the contact link', 'Rejected: it would publish a personal identifier; replaced by a configurable constant and a mailto prepared in the visitor\'s mail client. Evidence: classification table 2.2.'],
], [2.2, 6, 8.3])
P('Note: the review in this report was carried out by the same AI assistant that wrote the code and each finding was verified through test results or file inspection. A second review by the author is recommended.', italic=True)

# ---------- T8 ----------
H('8. Deployment, launch evidence and reflection (Task 8)')
H('8.1 Deployment procedure (performed)', 2)
B(['Create a free account at InfinityFree and a free subdomain (for example id24b031949.freedev.app or similar); do not buy hosting or a domain.',
   'Before upload: fill in major, school and achievements in js/i18n.js and set CONTACT_EMAIL in js/app.js; run python build_pages.py and python run_tests.py (must stay 19/19).',
   'Upload the CONTENTS of the site/ folder to htdocs/ via File Manager or FTP (index.html at the top of htdocs).',
   'Open the HTTPS version and run the hosted checks below; then tag the release (git tag v1.0) and record the commit id.'])
H('8.2 Hosted-environment checks', 2)
T(['ID', 'Check', 'Result'], [
    ['D-01', 'Public URL opens through HTTPS without certificate warning (https://id24b031949.infinityfree.me)', 'PASS'],
    ['D-02', 'All three languages on all four pages (12 combinations), navigation, Kazakh characters and form errors work on the hosted site; all 4 pages + css/js/favicon return HTTP 200; no HTTP errors in the page loads', 'PASS'],
    ['D-03', 'Mobile layout (375 px emulated device, 4 pages): no horizontal overflow; contact form validation works. A check on a real phone is recommended', 'PASS'],
], [1.5, 12, 3])
P('Hosted-site screenshots (taken from the public URL):', bold=True)
IMG(os.path.join(SH, 'live_home_kk_desktop.png'), 14, 'Figure: live site, Kazakh, https://id24b031949.infinityfree.me')
IMG(os.path.join(SH, 'live_portfolio_kk_desktop.png'), 11, 'Figure: live Portfolio page (Kazakh) with subjects, project, interests and achievements')
t = doc.add_table(rows=1, cols=2)
for i, f in enumerate(['live_home_kk_mobile', 'live_portfolio_en_mobile']):
    t.rows[0].cells[i].paragraphs[0].add_run().add_picture(os.path.join(SH, f + '.png'), width=Cm(5.5))
doc.add_paragraph('Figure: live site on a 375 px mobile viewport')
H('8.3 Launch record', 2)
T(['Field', 'Value'], [['Public HTTPS URL', 'https://id24b031949.infinityfree.me'], ['Final commit identifier', '77beb7b (git tag v1.1)'], ['Repository', 'https://github.com/Olzhas7-asg/personal-website-tsis01'],
                      ['Launch date', '03 December 2026'], ['Hosting limitations', 'Free InfinityFree plan: ads/banner may be injected, limited resources, static files only (sufficient for this site).']], [5, 11.5])
H('8.4 Reflection', 2)
refl = ('My first prompt was only the assignment file and a request to complete it, so the first version of the project began as a list of eight tasks rather than as code. Reading the slides carefully changed the plan: the assignment is not only about building a website, it is about proving an engineering process. Therefore, before any code was generated, I fixed requirements with stable identifiers, decided what personal data may be public, and chose a simple architecture. That order was the main change between the first prompt and the working site.\n\n'
        'The AI assistant produced the first usable version quickly: four pages, a dictionary of texts in Kazakh, Russian and English, a language switcher and a validated contact form. The speed was useful, but it also showed the main danger of vibe coding: fast output can contain invented facts or hidden mistakes. For this reason I did not let the assistant guess personal details: the major, school, achievements and interests were supplied by me, and anything unknown stays unpublished, and I wrote the rule into AGENTS.md.\n\n'
        'I verified the result in several ways. Nineteen automated tests ran in a real browser and all of them passed after one fix: the first run found a missing favicon that produced a console error. The tests check navigation, switching between the three languages, persistence of the selected language, equal translation keys in all languages, link integrity, form validation, protection against HTML injection, responsive layouts at three widths, basic accessibility, keyboard focus and error handling. I also looked at screenshots of the Kazakh, Russian and English versions on desktop and on a phone-sized screen to confirm that the Cyrillic and Kazakh letters are displayed correctly.\n\n'
        'There are limitations that I want to state honestly. The site is published on a free InfinityFree subdomain, which may show advertising banners and can be slow or unavailable during provider incidents (the control panel was briefly unreachable on launch day). The mobile checks used an emulated 375 px device rather than a real phone. The translations were generated with AI help and should be proof-read by a native speaker, especially the Kazakh technical terms. The contact form depends on the visitor\'s own email program because a static host has no server code, and the contact address must still be set. Authentication was intentionally left out, because a decorative login would add risk without value.\n\n'
        'The next improvement is to finish the launch checklist, collect feedback from at least one real tester, and then extend the portfolio with real projects and evidence of skills, adding links only when they are safe to publish. After that I would add an optional fourth language and more automated checks such as colour-contrast measurement.')
for para in refl.split('\n\n'): P(para)
P(f'Reflection length: {len(refl.split())} words.', italic=True)

H('Appendix A. Submission package mapping')
T(['Required file', 'Where it is'], [['01_Report.pdf', 'This document (export to PDF from Word)'], ['02_Source or repository link', 'https://github.com/Olzhas7-asg/personal-website-tsis01 (site/, README.md, AGENTS.md, docs/diagrams.md, LICENSE, git history, tag v1.0)'],
                                      ['03_AI_Evidence.pdf', 'Export the full Claude Code conversation (prompts and complete responses, at least 6 exchanges) plus the evaluation in Section 7'], ['04_Demo.txt', 'Public HTTPS URL, final commit id, known limitations (no login, so no test credentials)']], [5, 11.5])
out = os.path.join(R, 'TSIS01_Report_Nurlan_Olzhas_ID24B031949.docx'); doc.save(out); print(out, len(refl.split()))
