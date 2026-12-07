"""Write the short holding pages (Pricing, Case studies) from the blog shell.

Usage: cd tools && python3 build_simple_pages.py   (then run build_site_chrome.py)

Each page keeps the blog page's head, wave background and grain, with its own
hero text and a Book a Call button.
"""
import os

from build_service_pages import ROOT

CAL = 'https://cal.com/chehan-karunaratne/30min'

PAGES = [
    {
        'slug': 'pricing',
        'title': 'Pricing',
        'meta': 'Pricing for forward-deployed GTM engineering with keelGTM.',
        'label': 'Pricing',
        'h1': 'Clear pricing.<br>No <em>surprises.</em>',
        'p': 'Published pricing goes up here soon. Book a 30 minute call and I will give you a number on the call.',
    },
    {
        'slug': 'case-studies',
        'title': 'Case studies',
        'meta': 'Case studies of GTM systems keelGTM has built for Australian B2B teams.',
        'label': 'Case studies',
        'h1': 'Real builds.<br>Real <em>numbers.</em>',
        'p': 'Full write-ups go up here as each client signs off on sharing them. Book a call and I will walk you through recent builds.',
    },
]

CSS = '''
    .simple-cta { margin-top:2.2rem; }
    .simple-cta .btn-nav { display:inline-block; padding:14px 28px; font-size:14px; }
'''


def build(pg, shell):
    s = shell.replace('<title>Blog | keelGTM</title>',
                      '<title>%s | keelGTM</title>\n  <meta name="description" content="%s">' % (pg['title'], pg['meta']))
    s = s.replace('</style>', CSS + '  </style>', 1)
    hero = ('  <section class="hero playbook-hero">\n'
            '    <div class="hero-content">\n'
            '      <span class="hero-label">%s</span>\n'
            '      <h1>%s</h1>\n'
            '      <p>%s</p>\n'
            '      <div class="simple-cta"><a href="%s" class="btn-nav" target="_blank">Book a 30 minute call</a></div>\n'
            '    </div>\n'
            '  </section>\n\n') % (pg['label'], pg['h1'], pg['p'], CAL)
    a = s.index('  <section class="hero playbook-hero">')
    b = s.index('  <footer')
    return s[:a] + hero + s[b:]


def main():
    shell = open(os.path.join(ROOT, 'pages', 'blog.html')).read()
    for pg in PAGES:
        out = os.path.join(ROOT, 'pages', pg['slug'] + '.html')
        open(out, 'w').write(build(pg, shell))
        print('wrote', os.path.relpath(out, ROOT))


if __name__ == '__main__':
    main()
