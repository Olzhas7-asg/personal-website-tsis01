import http.server, threading, functools, json, os, re
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, 'site')
SHOTS = os.path.join(ROOT, 'docs', 'shots')
os.makedirs(SHOTS, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a,**k): pass
H = functools.partial(Q, directory=SITE)
import functools as _f
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8765), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
B = 'http://127.0.0.1:8765/'
res = []
def rec(id_, name, ok, note=''):
    res.append((id_, name, 'PASS' if ok else 'FAIL', note)); print(id_, name, 'PASS' if ok else 'FAIL', note)

pages = ['index.html', 'education.html', 'portfolio.html', 'contact.html']
with sync_playwright() as p:
    br = p.chromium.launch(channel='msedge')
    ctx = br.new_context(viewport={'width': 1280, 'height': 800})
    pg = ctx.new_page()
    errors = []
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)

    # T01 navigation reaches all pages
    ok = True
    pg.goto(B + 'index.html?lang=en')
    for name in ['Education', 'Portfolio', 'Contact', 'Home']:
        pg.click(f'nav a:text-is("{name}")'); pg.wait_for_load_state()
        ok &= pg.url.split('?')[0].endswith({'Education': 'education', 'Portfolio': 'portfolio', 'Contact': 'contact', 'Home': 'index'}[name] + '.html')
    rec('T01', 'Navigation between all four pages', ok)

    # T02 language switch on every page + persistence while navigating
    ok = True; notes = []
    exp = {'kk': 'Білім', 'ru': 'Образование', 'en': 'Education'}
    for pgname in pages:
        pg.goto(B + pgname + '?lang=en')
        for l in ['kk', 'ru', 'en']:
            pg.click(f'button[data-lang={l}]')
            got = pg.inner_text('nav a:nth-child(1) >> xpath=ancestor::ul/li[2]/a')
            if got != exp[l] or pg.get_attribute('html', 'lang') != l: ok = False; notes.append((pgname, l, got))
    rec('T02', 'Language switching KK/RU/EN on every page', ok, str(notes))
    pg.goto(B + 'index.html?lang=en'); pg.click('button[data-lang=kk]'); pg.click('nav a:text-is("Білім")'); pg.wait_for_load_state()
    rec('T03', 'Chosen language is kept after navigation', pg.get_attribute('html', 'lang') == 'kk' and 'lang=kk' in pg.url)
    pg.reload(); rec('T04', 'Language restored from localStorage on a plain URL', (pg.goto(B + 'education.html') and pg.get_attribute('html', 'lang') == 'kk'))

    # T05 dictionary parity (static)
    src = open(os.path.join(SITE, 'js', 'i18n.js'), encoding='utf-8').read()
    keys = {l: set(re.findall(r'"([a-z]+\.?[A-Za-z0-9]*)":', blk)) for l, blk in zip(['en', 'ru', 'kk'], re.split(r'\n(?:ru|kk):\{', src))}
    rec('T05', 'Translation key parity KK = RU = EN', keys['en'] == keys['ru'] == keys['kk'], f"{len(keys['en'])} keys each")
    # T06 all data-i18n keys exist
    used = set()
    for f in pages: used |= set(re.findall(r'data-i18n="([^"]+)"', open(os.path.join(SITE, f), encoding='utf-8').read()))
    rec('T06', 'Every data-i18n key used in HTML exists in dictionary', used <= keys['en'], str(used - keys['en']))

    # T07 page titles per language
    pg.goto(B + 'contact.html?lang=ru'); t_ru = pg.title(); pg.goto(B + 'contact.html?lang=kk'); t_kk = pg.title()
    rec('T07', 'Page metadata (title) translated', t_ru.startswith('Контакты') and t_kk.startswith('Байланыс'), f'{t_ru} | {t_kk}')

    # T08 link integrity
    ok = True; bad = []
    for f in pages:
        pg.goto(B + f)
        for h in pg.eval_on_selector_all('a[href],link[href],script[src],img[src]', 'e=>e.map(x=>x.getAttribute("href")||x.getAttribute("src"))'):
            if h.startswith('#') or h.startswith('https://github.com/llifwx/'): continue
            r = ctx.request.get(B + h)
            if r.status != 200: ok = False; bad.append((f, h, r.status))
    rec('T08', 'All internal links and assets return HTTP 200', ok, str(bad))

    # T09 form validation (empty) + errors translated
    pg.goto(B + 'contact.html?lang=ru'); pg.click('button.btn')
    e1 = pg.inner_text('#err-n'); rec('T09', 'Form: empty submit shows translated errors', 'имя' in e1.lower() and pg.get_attribute('#n', 'aria-invalid') == 'true', e1)
    pg.click('button[data-lang=kk]'); e2 = pg.inner_text('#err-e')
    rec('T10', 'Form: error messages re-translate on language switch', 'email' in e2.lower() and 'Дұрыс' in e2, e2)
    pg.fill('#n', 'Aigerim'); pg.fill('#e', 'bad@mail'); pg.fill('#m', 'Hello there, nice site!'); pg.click('button.btn')
    rec('T11', 'Form: invalid email rejected', pg.inner_text('#err-e') != '' and pg.inner_text('#res') == '')
    pg.fill('#e', 'aigerim@example.com'); pg.click('button.btn')
    rec('T12', 'Form: valid input accepted', pg.inner_text('#err-e') == '' and 'Рахмет' in pg.inner_text('#res'))
    # XSS-ish input must not be rendered as HTML
    pg.fill('#n', '<img src=x onerror=alert(1)>'); pg.click('button.btn')
    rec('T13', 'Security: HTML in input is never injected into the DOM', pg.query_selector('#res img') is None)

    # T14 responsive: no horizontal overflow at 375 / 768 / 1280
    ok = True; notes = []
    for w in [375, 768, 1280]:
        pg.set_viewport_size({'width': w, 'height': 800})
        for f in pages:
            pg.goto(B + f + '?lang=ru')
            ov = pg.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
            if ov > 0: ok = False; notes.append((w, f, ov))
    rec('T14', 'Responsive: no horizontal scroll at 375/768/1280 px', ok, str(notes))

    # T15 accessibility basics
    pg.set_viewport_size({'width': 1280, 'height': 800}); ok = True; notes = []
    for f in pages:
        pg.goto(B + f + '?lang=en')
        r = pg.evaluate('''()=>({h1:document.querySelectorAll("h1").length,lang:document.documentElement.lang,
          skip:!!document.querySelector("a.skip"),main:!!document.querySelector("main"),
          unlabeled:[...document.querySelectorAll("input,textarea")].filter(i=>!document.querySelector("label[for="+i.id+"]")).length,
          current:!!document.querySelector("nav [aria-current=page]"),charset:document.characterSet})''')
        if not (r['h1'] == 1 and r['skip'] and r['main'] and r['unlabeled'] == 0 and r['current'] and r['charset'] == 'UTF-8'): ok = False; notes.append((f, r))
    rec('T15', 'Accessibility: one h1, skip link, labels, aria-current, UTF-8', ok, str(notes))

    # T16 keyboard: Tab reaches language buttons; skip link first
    pg.goto(B + 'index.html'); pg.keyboard.press('Tab'); first = pg.evaluate('document.activeElement.className')
    rec('T16', 'Keyboard: first Tab stop is the skip link', first == 'skip', first)

    # T18 no JS errors
    rec('T18', 'No JavaScript/console errors during test run', not errors, str(errors))
    # T17 graceful failure: missing page -> 404 does not crash site
    r = ctx.request.get(B + 'nope.html'); rec('T17', 'Error handling: unknown URL returns 404 (no crash)', r.status == 404)
    # T19 no secrets / external requests
    allsrc = ''.join(open(os.path.join(SITE, f), encoding='utf-8').read() for f in pages) + src + open(os.path.join(SITE, 'js', 'app.js'), encoding='utf-8').read()
    rec('T19', 'No external requests, trackers or secrets in source', not re.search(r'https?://(?!127|github\.com/llifwx/)|api[_-]?key|password|secret', allsrc, re.I))

    # Screenshots
    pg.set_viewport_size({'width': 1280, 'height': 800})
    for l in ['en', 'ru', 'kk']:
        pg.goto(B + f'index.html?lang={l}'); pg.wait_for_timeout(1000); pg.screenshot(path=f'{SHOTS}/home_{l}_desktop.png')
    for f in ['education', 'portfolio']:
        pg.goto(B + f'{f}.html?lang=kk'); pg.wait_for_timeout(1000); pg.screenshot(path=f'{SHOTS}/{f}_kk_desktop.png')
    pg.goto(B + 'contact.html?lang=en'); pg.click('button.btn'); pg.wait_for_timeout(300); pg.screenshot(path=f'{SHOTS}/contact_en_errors.png')
    m = br.new_context(viewport={'width': 375, 'height': 812}, device_scale_factor=2, is_mobile=True, has_touch=True).new_page()
    for l in ['en', 'ru', 'kk']:
        m.goto(B + f'index.html?lang={l}'); m.wait_for_timeout(1000); m.screenshot(path=f'{SHOTS}/home_{l}_mobile.png')
    m.goto(B + 'contact.html?lang=ru'); m.click('button.btn'); m.wait_for_timeout(300); m.screenshot(path=f'{SHOTS}/contact_ru_mobile.png')
    br.close()
    json.dump(res, open(os.path.join(ROOT, 'docs', 'test_results.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(sum(r[2] == 'PASS' for r in res), '/', len(res), flush=True); os._exit(0)

json.dump(res, open(os.path.join(ROOT, 'docs', 'test_results.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(sum(r[2] == 'PASS' for r in res), '/', len(res))
