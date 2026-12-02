from PIL import Image, ImageDraw, ImageFont
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'docs', 'img'); os.makedirs(OUT, exist_ok=True)
F = lambda s, b=False: ImageFont.truetype('C:/Windows/Fonts/%s.ttf' % ('arialbd' if b else 'arial'), s)

def box(d, xy, text, fill='#e0f2fe', f=F(18), outline='#0369a1'):
    d.rounded_rectangle(xy, 10, fill=fill, outline=outline, width=2)
    x0, y0, x1, y1 = xy
    lines = text.split('\n'); h = len(lines) * 24
    for i, l in enumerate(lines):
        w = d.textlength(l, font=f); d.text(((x0 + x1 - w) / 2, (y0 + y1 - h) / 2 + i * 24), l, fill='#0f172a', font=f)

def arrow(d, a, b, label=None, dashed=False):
    d.line([a, b], fill='#334155', width=2)
    import math
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (0.45, -0.45):
        d.line([b, (b[0] - 14 * math.cos(ang - s), b[1] - 14 * math.sin(ang - s))], fill='#334155', width=2)
    if label: d.text(((a[0] + b[0]) / 2 + 6, (a[1] + b[1]) / 2 - 22), label, fill='#475569', font=F(15))

# 1. Sitemap
im = Image.new('RGB', (1000, 420), 'white'); d = ImageDraw.Draw(im)
box(d, (400, 20, 600, 80), 'Site root\n(language: KK/RU/EN)', '#fef3c7', outline='#b45309')
pages = [('Home\nindex.html', 40), ('Education\neducation.html', 280), ('Portfolio\nportfolio.html', 520), ('Contact\ncontact.html', 760)]
for t, x in pages:
    box(d, (x, 160, x + 200, 230), t); arrow(d, (500, 80), (x + 100, 160))
for x, t in [(40, 'Intro, about,\ncards to sections'), (280, 'KBTU, major,\nschool, plans'), (520, 'Subjects, project,\ninterests'), (760, 'Validated form,\nprivacy statement')]:
    box(d, (x, 290, x + 200, 360), t, '#f1f5f9', F(16), '#64748b'); d.line([(x + 100, 230), (x + 100, 290)], fill='#94a3b8', width=2)
d.text((20, 385), 'Every page: header navigation + language switcher (KK | RU | EN) + footer privacy statement', fill='#334155', font=F(16))
im.save(f'{OUT}/sitemap.png')

# 2. Wireframes desktop + mobile
im = Image.new('RGB', (1100, 520), 'white'); d = ImageDraw.Draw(im)
d.text((20, 8), 'Desktop (1280 px)', fill='#0f172a', font=F(18, True))
d.rectangle((20, 40, 720, 500), outline='#0f172a', width=2)
d.rectangle((20, 40, 720, 80), fill='#cbd5e1'); d.text((30, 50), 'N. Olzhas     Home  Education  Portfolio  Contact            [KK][RU][EN]', fill='#0f172a', font=F(14))
d.ellipse((50, 110, 150, 210), outline='#0f172a', width=2); d.text((75, 150), 'Avatar', font=F(14), fill='#0f172a')
d.text((180, 120), 'Hello, I am', fill='#475569', font=F(16)); d.text((180, 145), 'NURLAN OLZHAS', fill='#0f172a', font=F(26, True)); d.text((180, 185), 'Short introduction line', fill='#475569', font=F(16))
d.text((50, 240), 'About me', fill='#0369a1', font=F(18, True)); [d.line([(50, 275 + i * 18), (690, 275 + i * 18)], fill='#cbd5e1', width=6) for i in range(3)]
for i in range(3): d.rectangle((50 + i * 215, 350, 245 + i * 215, 440), outline='#0f172a', width=2); d.text((70 + i * 215, 385), ['Education', 'Portfolio', 'Contact'][i], fill='#0f172a', font=F(16))
d.rectangle((20, 470, 720, 500), fill='#e2e8f0'); d.text((30, 476), 'Privacy statement · copyright', fill='#475569', font=F(14))
d.text((780, 8), 'Mobile (375 px)', fill='#0f172a', font=F(18, True))
d.rectangle((780, 40, 1000, 500), outline='#0f172a', width=2)
d.rectangle((780, 40, 1000, 110), fill='#cbd5e1'); d.text((790, 48), 'N. Olzhas  [KK][RU][EN]', fill='#0f172a', font=F(13)); d.text((790, 78), 'Home Edu Port. Contact', fill='#0f172a', font=F(13))
d.ellipse((850, 125, 930, 205), outline='#0f172a', width=2); d.text((870, 225), 'NURLAN', fill='#0f172a', font=F(20, True)); d.text((870, 250), 'OLZHAS', fill='#0f172a', font=F(20, True))
for i in range(3): d.rectangle((795, 295 + i * 62, 985, 345 + i * 62), outline='#0f172a', width=2); d.text((840, 312 + i * 62), ['Education', 'Portfolio', 'Contact'][i], font=F(14), fill='#0f172a')
d.rectangle((780, 480, 1000, 500), fill='#e2e8f0')
im.save(f'{OUT}/wireframes.png')

# 3. Sequence diagram: language switching
im = Image.new('RGB', (1000, 520), 'white'); d = ImageDraw.Draw(im)
xs = {'Visitor': 100, 'Browser UI (button)': 380, 'app.js': 640, 'i18n.js dictionary': 880}
for n, x in xs.items():
    box(d, (x - 80, 20, x + 80, 70), n, '#e0f2fe', F(15)); d.line([(x, 70), (x, 500)], fill='#94a3b8', width=2)
steps = [(100, 380, 'click [KK]', 110), (380, 640, 'apply("kk")', 160), (640, 880, 'get texts for "kk"', 210), (880, 640, 'dictionary entries', 260),
         (640, 380, 'set textContent, html lang,\ntitle, aria-pressed', 310), (640, 640, '', 0), (640, 380, 'save localStorage + ?lang=kk', 400), (380, 100, 'page shown in Kazakh', 450)]
for a, b, l, y in steps:
    if y == 0: continue
    arrow(d, (a, y), (b, y), None)
    for i, line in enumerate(l.split('\n')): d.text((min(a, b) + 10, y - 24 - 16 * (len(l.split('\n')) - 1 - i)), line, fill='#334155', font=F(14))
d.text((20, 495), 'Use-case / sequence: language switching (Mermaid source in docs/diagrams.md)', fill='#475569', font=F(14))
im.save(f'{OUT}/sequence.png')

# 4. Component diagram
im = Image.new('RGB', (1000, 420), 'white'); d = ImageDraw.Draw(im)
box(d, (380, 20, 620, 90), 'HTML pages\nindex / education /\nportfolio / contact', '#fef3c7', F(15), '#b45309')
box(d, (60, 190, 300, 270), 'css/style.css\nlayout, theme, responsive', '#e0f2fe', F(15))
box(d, (380, 190, 620, 270), 'js/app.js\nlanguage switch, form\nvalidation, navigation', '#dcfce7', F(15), '#15803d')
box(d, (700, 190, 940, 270), 'js/i18n.js\nKK / RU / EN\ndictionary (content)', '#ede9fe', F(15), '#6d28d9')
box(d, (380, 340, 620, 400), 'localStorage\n(language only)', '#f1f5f9', F(15), '#64748b')
arrow(d, (440, 90), (200, 190), 'links'); arrow(d, (500, 90), (500, 190), 'loads'); arrow(d, (560, 90), (820, 190), 'loads')
arrow(d, (620, 230), (700, 230), 'reads'); arrow(d, (500, 270), (500, 340), 'stores')
im.save(f'{OUT}/components.png')

# 5. Agile iterations / process
im = Image.new('RGB', (1000, 200), 'white'); d = ImageDraw.Draw(im)
for i, t in enumerate(['Requirements', 'Design', 'Coding', 'Testing', 'Launch']):
    box(d, (20 + i * 195, 60, 190 + i * 195, 130), t, ['#e0f2fe', '#fef3c7', '#dcfce7', '#ede9fe', '#fee2e2'][i], F(20, True))
    if i: arrow(d, (190 + (i - 1) * 195, 95), (20 + i * 195, 95))
im.save(f'{OUT}/process.png'); print('diagrams ok')
