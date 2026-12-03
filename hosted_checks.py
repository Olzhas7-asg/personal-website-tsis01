import os, json
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(R, 'docs', 'shots'); U = 'https://id24b031949.infinityfree.me/'
out = {}
with sync_playwright() as p:
    br = p.chromium.launch(channel='msedge')
    ctx = br.new_context(viewport={'width': 1280, 'height': 800}); pg = ctx.new_page()
    errs = []; pg.on('response', lambda r: errs.append((r.url, r.status)) if r.status >= 400 else None)
    pg.goto(U + '?lang=en', wait_until='networkidle', timeout=40000); pg.wait_for_timeout(1500)
    out['https'] = pg.url.startswith('https://'); out['title_en'] = pg.title()
    pages = ['index.html', 'education.html', 'portfolio.html', 'contact.html']
    exp = {'kk': 'Білім', 'ru': 'Образование', 'en': 'Education'}; ok = True; notes = []
    for f in pages:
        for l in ['kk', 'ru', 'en']:
            pg.goto(U + f + '?lang=' + l, wait_until='networkidle', timeout=40000); pg.wait_for_timeout(500)
            got = pg.inner_text('nav li:nth-child(2) a')
            if got != exp[l] or pg.get_attribute('html', 'lang') != l: ok = False; notes.append((f, l, got))
    out['lang_all_pages'] = ok; out['lang_notes'] = notes
    bad = []
    for f in pages + ['img/avatar.jpg', 'css/style.css', 'js/app.js', 'js/i18n.js', 'favicon.svg']:
        r = ctx.request.get(U + f);
        if r.status != 200: bad.append((f, r.status))
    out['assets_bad'] = bad; out['http_errors'] = [e for e in errs if 'favicon.ico' not in e[0]]
    pg.goto(U + 'contact.html?lang=kk', wait_until='networkidle'); pg.click('button.btn'); pg.wait_for_timeout(300)
    out['form_err_kk'] = pg.inner_text('#err-n')
    pg.set_viewport_size({'width': 1280, 'height': 800})
    for l in ['en', 'ru', 'kk']:
        pg.goto(U + f'index.html?lang={l}', wait_until='networkidle'); pg.wait_for_timeout(1200); pg.screenshot(path=f'{S}/live_home_{l}_desktop.png')
    pg.goto(U + 'portfolio.html?lang=kk', wait_until='networkidle'); pg.wait_for_timeout(1200); pg.screenshot(path=f'{S}/live_portfolio_kk_desktop.png', full_page=True)
    m = br.new_context(viewport={'width': 375, 'height': 812}, device_scale_factor=2, is_mobile=True, has_touch=True).new_page()
    ov = []
    for f in pages:
        m.goto(U + f + '?lang=ru', wait_until='networkidle'); m.wait_for_timeout(800)
        ov.append(m.evaluate('document.documentElement.scrollWidth-document.documentElement.clientWidth'))
    out['mobile_overflow'] = ov
    m.goto(U + 'index.html?lang=kk', wait_until='networkidle'); m.wait_for_timeout(1200); m.screenshot(path=f'{S}/live_home_kk_mobile.png')
    m.goto(U + 'portfolio.html?lang=en', wait_until='networkidle'); m.wait_for_timeout(1200); m.screenshot(path=f'{S}/live_portfolio_en_mobile.png')
    json.dump(out, open(os.path.join(R, 'docs', 'hosted_results.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False)); os._exit(0)
