"""Write the shared nav and footer into every page.

Usage: cd tools && python3 build_site_chrome.py

Run it last, after build_service_pages.py and build_simple_pages.py, because
those copy their shell from pages/blog.html. It replaces each page's
<nav id="navbar"> and <footer> blocks, links assets/css/site-chrome.css
and assets/js/site-nav.js once per page, and sets every browser tab title to
plain "keelGTM" (Chehan wants the same tab name on every page).
"""
import glob
import os
import re

from build_service_pages import ROOT, MENU, CHEV

CAL = 'https://cal.com/chehan-karunaratne/30min'
CORE = 'forward-deployed-gtm-engineering'
CORE_LINE = 'Your own GTM engineer, without the hire.'
CSS_V, JS_V = 1, 1


def links(p):
    """Top-level destinations, in nav order. p is the path prefix to the site root."""
    home = p + 'index.html'
    return [
        ('process', home + '#process', 'Process'),
        ('case-studies', p + 'pages/case-studies.html', 'Case studies'),
        ('blog', p + 'pages/blog.html', 'Blog'),
        ('about', home + '#team', 'About'),
    ]


def service_links(p, current, core_cls, indent):
    out = ''
    for slug, name in MENU:
        cls = []
        if slug == CORE:
            cls.append(core_cls)
        if slug == current:
            cls.append('current')
        c = ' class="%s"' % ' '.join(cls) if cls else ''
        label = name + ('<small>%s</small>' % CORE_LINE if slug == CORE and core_cls == 'nav-core' else '')
        out += '%s<a href="%spages/%s.html"%s>%s</a>\n' % (indent, p, slug, c, label)
        if slug == CORE and core_cls == 'nav-core':
            out += indent + '<span class="nav-menu-label">Built inside it</span>\n'
    return out


def nav(p, current):
    cur = lambda key: ' class="current"' if key == current else ''
    top = ''.join('        <a href="%s"%s>%s</a>\n' % (href, cur(k), name) for k, href, name in links(p))
    panel_top = ''.join('        <a href="%s"%s>%s</a>\n' % (href, cur(k), name) for k, href, name in links(p))
    services = service_links(p, current, 'nav-core', '            ')
    core, rest = services.split('            <span class="nav-menu-label">Built inside it</span>\n')
    return ('<nav id="navbar">\n'
            '    <div class="nav-inner">\n'
            '      <a href="%sindex.html" class="nav-logo">\n' % p
            + '        <img src="%sassets/logos/1.svg" alt="keelGTM" height="24" width="auto">\n' % p
            + '      </a>\n'
            '      <div class="nav-links">\n'
            '        <div class="nav-drop">\n'
            '          <button type="button" aria-expanded="false">What I Build ' + CHEV + '</button>\n'
            '          <div class="nav-menu">\n' + services + '          </div>\n'
            '        </div>\n' + top
            + '      </div>\n'
            '      <div class="nav-right">\n'
            '        <a href="' + CAL + '" class="btn-nav" target="_blank">Book a Call</a>\n'
            '        <button type="button" class="nav-burger" aria-expanded="false" aria-label="Open menu"><span></span><span></span><span></span></button>\n'
            '      </div>\n'
            '    </div>\n'
            '    <div class="nav-panel">\n'
            + core.replace('            ', '        ')
            + '        <div class="nav-sub">\n' + rest.replace('            ', '          ') + '        </div>\n'
            '        <hr>\n' + panel_top
            + '        <a href="' + CAL + '" class="btn-nav" target="_blank">Book a Call</a>\n'
            '    </div>\n'
            '  </nav>')


def footer(p, current):
    company = ''.join('        <a href="%s">%s</a>\n' % (href, name) for _, href, name in links(p))
    return ('<footer class="site-foot">\n'
            '    <div class="foot-top">\n'
            '      <div class="foot-brand">\n'
            '        <img src="%sassets/logos/1.svg" alt="keelGTM">\n' % p
            + '        <p>Forward-deployed GTM engineering for Australian B2B teams. I build the systems your revenue team runs on.</p>\n'
            '        <a href="' + CAL + '" class="btn-nav" target="_blank">Book a Call</a>\n'
            '      </div>\n'
            '      <div class="foot-cols">\n'
            '        <div class="foot-col">\n'
            '          <h3>What I Build</h3>\n'
            + service_links(p, None, 'foot-core', '          ')
            + '        </div>\n'
            '        <div class="foot-col">\n'
            '          <h3>Company</h3>\n'
            + company.replace('        <a', '          <a')
            + '        </div>\n'
            '        <div class="foot-col">\n'
            '          <h3>Contact</h3>\n'
            '          <a href="' + CAL + '" target="_blank">Book a call</a>\n'
            '          <a href="mailto:chehan@keelgtm.com">chehan@keelgtm.com</a>\n'
            '          <a href="https://www.linkedin.com/company/keelgtm/" target="_blank">LinkedIn</a>\n'
            '        </div>\n'
            '      </div>\n'
            '    </div>\n'
            '    <div class="foot-base">\n'
            '      <span>&copy; 2026 keelGTM</span>\n'
            '      <span class="footer-tagline">Just keel it<span class="orange-dot">.</span></span>\n'
            '    </div>\n'
            '  </footer>')


def apply(path):
    rel = os.path.relpath(path, ROOT)
    p = '' if os.path.dirname(rel) == '' else '../'
    current = os.path.splitext(os.path.basename(rel))[0]
    s = open(path).read()
    for tag, block in (('nav', nav(p, current)), ('footer', footer(p, current))):
        pat = r'<nav id="navbar">.*?</nav>' if tag == 'nav' else r'<footer[^>]*>.*?</footer>'
        s, n = re.subn(pat, lambda m: block, s, count=1, flags=re.S)
        if n != 1:
            raise SystemExit('%s: no <%s> block found' % (rel, tag))
    s = re.sub(r'<title>[^<]*</title>', '<title>keelGTM</title>', s, count=1)
    s = re.sub(r'\s*<link rel="stylesheet" href="[./]*assets/css/site-chrome\.css[^"]*">', '', s)
    s = re.sub(r'\s*<script src="[./]*assets/js/site-nav\.js[^"]*"></script>', '', s)
    s = s.replace('</head>', '  <link rel="stylesheet" href="%sassets/css/site-chrome.css?v=%d">\n</head>' % (p, CSS_V), 1)
    s = s.replace('</body>', '  <script src="%sassets/js/site-nav.js?v=%d"></script>\n</body>' % (p, JS_V), 1)
    open(path, 'w').write(s)
    print('chrome ->', rel)


def main():
    for path in [os.path.join(ROOT, 'index.html')] + sorted(glob.glob(os.path.join(ROOT, 'pages', '*.html'))):
        apply(path)


if __name__ == '__main__':
    main()
