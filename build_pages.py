import os
head = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Nurlan Olzhas</title><meta name="description" content="Personal website of Nurlan Olzhas, KBTU student">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="css/style.css"></head>
<body data-page="%s"><a class="skip" href="#main" data-i18n="skip">Skip to content</a>
<header><div class="bar"><a class="brand" href="index.html">N. Olzhas</a>
<nav aria-label="Main"><ul>
<li><a href="index.html"%s data-i18n="nav.home">Home</a></li>
<li><a href="education.html"%s data-i18n="nav.education">Education</a></li>
<li><a href="portfolio.html"%s data-i18n="nav.portfolio">Portfolio</a></li>
<li><a href="contact.html"%s data-i18n="nav.contact">Contact</a></li></ul></nav>
<div class="langs" role="group" aria-label="Language"><button type="button" data-lang="kk" lang="kk">KK</button><button type="button" data-lang="ru" lang="ru">RU</button><button type="button" data-lang="en" lang="en">EN</button></div></div></header>
<main id="main">
'''
foot = '''
</main><footer><p data-i18n="privacy">Privacy: no personal data is collected.</p><p data-i18n="footer"></p></footer>
<script src="js/i18n.js"></script><script src="js/app.js"></script></body></html>
'''
cur = ' aria-current="page"'
pages = {
'index': '''<section class="hero"><img class="avatar" src="img/avatar.jpg" width="160" height="160" alt="Photo of Nurlan Olzhas" data-i18n-alt="home.alt"><div><p class="lead" data-i18n="home.hi">Hello, I am</p><h1 data-i18n="home.name">Nurlan Olzhas</h1><p class="lead" data-i18n="home.lead">KBTU student.</p></div></section>
<h2 data-i18n="home.about">About me</h2><p data-i18n="home.aboutText"></p>
<h2 data-i18n="home.cards">Explore</h2><div class="grid">
<a class="card" href="education.html"><h3 data-i18n="home.c1">Education</h3><p data-i18n="home.c1t"></p></a>
<a class="card" href="portfolio.html"><h3 data-i18n="home.c2">Portfolio</h3><p data-i18n="home.c2t"></p></a>
<a class="card" href="contact.html"><h3 data-i18n="home.c3">Contact</h3><p data-i18n="home.c3t"></p></a></div>''',
'education': '''<h1 data-i18n="edu.title">Education</h1><dl>
<dt data-i18n="edu.univ"></dt><dd data-i18n="edu.univV"></dd><dt data-i18n="edu.major"></dt><dd data-i18n="edu.majorV"></dd>
<dt data-i18n="edu.school"></dt><dd data-i18n="edu.schoolV"></dd><dt data-i18n="edu.plans"></dt><dd data-i18n="edu.plansV"></dd></dl>''',
'portfolio': '''<h1 data-i18n="pf.title">Portfolio</h1><h2 data-i18n="pf.subjects"></h2><div class="grid">
<article class="card"><h3 data-i18n="pf.s0"></h3><p data-i18n="pf.s0t"></p></article><article class="card"><h3 data-i18n="pf.s1"></h3><p data-i18n="pf.s1t"></p></article><article class="card"><h3 data-i18n="pf.s2"></h3><p data-i18n="pf.s2t"></p></article><article class="card"><h3 data-i18n="pf.s3"></h3><p data-i18n="pf.s3t"></p></article><article class="card"><h3 data-i18n="pf.s4"></h3><p data-i18n="pf.s4t"></p></article><article class="card"><h3 data-i18n="pf.s5"></h3><p data-i18n="pf.s5t"></p></article><article class="card"><h3 data-i18n="pf.s6"></h3><p data-i18n="pf.s6t"></p></article></div>
<h2 data-i18n="pf.projects"></h2><article class="card"><h3 data-i18n="pf.p1"></h3><p data-i18n="pf.p1t"></p><span class="tag">HTML</span> <span class="tag">CSS</span> <span class="tag">JavaScript</span></article>
<article class="card" style="margin-top:1rem"><h3 data-i18n="pf.p2"></h3><p data-i18n="pf.p2t"></p><span class="tag">TypeScript</span> <a href="https://github.com/llifwx/University-Management-System" target="_blank" rel="noopener noreferrer" data-i18n="pf.gh">GitHub</a></article>
<h2 data-i18n="pf.interests"></h2><p data-i18n="pf.iT"></p>
<h2 data-i18n="pf.ach"></h2><p data-i18n="pf.achT"></p>
<h2 data-i18n="pf.act"></h2><p data-i18n="pf.actT"></p>''',
'contact': '''<h1 data-i18n="ct.title">Contact</h1><p data-i18n="ct.intro"></p>
<form id="cf" novalidate><label for="n" data-i18n="ct.name"></label><input id="n" autocomplete="name" aria-describedby="err-n"><div class="err" id="err-n" role="alert"></div>
<label for="e" data-i18n="ct.email"></label><input id="e" type="email" autocomplete="email" aria-describedby="err-e"><div class="err" id="err-e" role="alert"></div>
<label for="m" data-i18n="ct.msg"></label><textarea id="m" rows="5" aria-describedby="err-m"></textarea><div class="err" id="err-m" role="alert"></div>
<button class="btn" type="submit" data-i18n="ct.send">Send</button><div class="ok" id="res" role="status"></div></form>''',
}
order = ['index', 'education', 'portfolio', 'contact']
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')
for p in order:
    c = [cur if q == p else '' for q in order]
    with open(os.path.join(base, p + '.html'), 'w', encoding='utf-8') as f:
        f.write(head % ((p,) + tuple(c)) + pages[p] + foot)
print('ok')
