"""Write the homepage "What I Build" section from the service data.

Usage: python3 tools/build_home_wib.py

Replaces everything between the WIB markers in index.html (markup, CSS and
scripts), so the homepage list and charts always match the service pages.
"""
import os
import re

from build_service_pages import ROOT, MENU, SERVICES, ICONS, ring

INDEX = os.path.join(ROOT, 'index.html')
BY_SLUG = {s['slug']: s for s in SERVICES}


def chart(svc, first):
    r = ring()
    wps = ''
    for i, (title, sub, icon) in enumerate(svc['steps']):
        wps += ('            <div class="wp" style="--dy:%dpx">\n' % svc['course'][i]
                + '              <div class="wp-mark">' + r + '<span class="wp-core">' + ICONS[icon].replace('../assets/', 'assets/') + '</span></div>\n'
                + '              <div class="wp-txt"><span class="wp-num">%02d</span><span class="wp-title">%s</span><span class="wp-sub">%s</span></div>\n' % (i + 1, title, sub)
                + '            </div>\n')
    return ('          <div class="chart%s">\n' % (' active' if first else '')
            + '            <svg class="route" aria-hidden="true"><path class="route-plan"/><path class="route-wake"/></svg>\n'
            + '            <img class="vessel" src="assets/logos/2.svg" alt="" aria-hidden="true">\n'
            + '            <div class="wps">\n' + wps + '            </div>\n'
            + '          </div>\n')


def section():
    items, charts = '', ''
    for k, (slug, name) in enumerate(MENU):
        svc = BY_SLUG[slug]
        items += ('        <div class="wib-item" role="button" tabindex="0" aria-expanded="false">\n'
                  '          <span class="wib-name">%s</span>\n'
                  '          <div class="wib-body"><div>\n'
                  '            <p>%s</p>\n'
                  '          </div></div>\n'
                  '        </div>\n') % (name, svc['line'])
        charts += chart(svc, k == 0)
    return ('    <div class="wib">\n'
            '      <div class="wib-head">\n'
            '        <span class="section-label">What I Build</span>\n'
            '        <h2>What I <em>Build.</em></h2>\n'
            '        <p class="wib-intro">Forward-deployed GTM engineering for Australian B2B teams. Six things I build, each with its own course.</p>\n'
            '      </div>\n'
            '      <div class="wib-list">\n        <svg class="wib-wave" aria-hidden="true"><path class="ww-plan"/><path class="ww-fill"/><circle class="ww-head" r="3.5"/></svg>\n' + items + '      </div>\n'
            '      <div class="wib-stage">\n'
            '        <div class="wib-stage-top"><span class="wib-count">01 / 06</span><span class="wib-stage-name"></span></div>\n'
            '        <div class="wib-charts">\n' + charts + '        </div>\n'
            '      </div>\n'
            '    </div>\n')


def put(s, tag, content):
    a, b = '<!-- %s:START -->' % tag, '<!-- %s:END -->' % tag
    return re.sub(re.escape(a) + r'.*?' + re.escape(b), lambda m: a + '\n' + content + b, s, count=1, flags=re.S)


def main():
    s = open(INDEX).read()
    css = open(os.path.join(ROOT, 'tools', 'chart.css')).read() + open(os.path.join(ROOT, 'tools', 'home_wib.css')).read()
    for tag in ('WIB-CSS', 'WIB-HTML', 'WIB-JS'):
        if '<!-- %s:START -->' % tag not in s:
            raise SystemExit('missing marker ' + tag)
    s = put(s, 'WIB-CSS', '  <style>\n' + css + '  </style>\n')
    s = put(s, 'WIB-HTML', section())
    s = put(s, 'WIB-JS', '  <script src="assets/js/keel-chart.js?v=2"></script>\n  <script src="assets/js/what-i-build.js?v=2"></script>\n')
    open(INDEX, 'w').write(s)
    print('updated index.html')


if __name__ == '__main__':
    main()
