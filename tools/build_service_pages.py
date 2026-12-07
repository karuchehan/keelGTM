"""Build the "What I Build" service pages from one template.

Usage: python3 tools/build_service_pages.py

Each service is a dict in SERVICES. The page shell (head, wave background,
grain, nav, footer) comes from pages/playbook.html so every page matches the
rest of the site. Output goes to pages/<slug>.html.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MENU = [
    ('forward-deployed-gtm-engineering', 'Forward-deployed GTM engineering'),
    ('tam-mapping', 'TAM mapping'),
    ('outbound-systems', 'Outbound systems'),
    ('crm-build', 'CRM build and cleanup'),
    ('custom-ai-agents', 'Custom AI agents'),
    ('live-reporting', 'Live reporting'),
]


def ico(body):
    return '<svg class="ico" viewBox="0 0 24 24">' + body + '</svg>'


ICONS = {
    'globe': ico('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/>'),
    'shield': ico('<path d="M12 3l7 3v6c0 4.4-3 7.6-7 9-4-1.4-7-4.6-7-9V6l7-3z"/><path d="M8.8 12.2l2.2 2.2 4.4-4.6"/>'),
    'layers': ico('<path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 13l9 5 9-5"/><path d="M3 17.5l9 5 9-5" opacity=".5"/>'),
    'refresh': ico('<path d="M20 11a8 8 0 1 0-2.3 5.7"/><path d="M20 5v6h-6"/>'),
    'compass': ico('<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5 5-2z"/>'),
    'flag': ico('<path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5"/>'),
    'wrench': ico('<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4 2.5-2.5z"/>'),
    'users': ico('<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.2c2.9.4 5 2.9 5 5.8"/>'),
    'anchor': ico('<circle cx="12" cy="5" r="2"/><path d="M12 7v14"/><path d="M5 13a7 7 0 0 0 14 0"/><path d="M8 11h8"/>'),
    'target': ico('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.3"/>'),
    'pen': ico('<path d="M4 20l4-1 11-11-3-3L5 16l-1 4z"/><path d="M14 6l3 3"/>'),
    'send': ico('<path d="M21 3L10 14"/><path d="M21 3l-7 18-4-7-7-4 18-7z"/>'),
    'route': ico('<circle cx="6" cy="6" r="2.2"/><circle cx="18" cy="18" r="2.2"/><path d="M8.2 6H15a3 3 0 0 1 0 6H9a3 3 0 0 0 0 6h6.8"/>'),
    'calendar': ico('<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/><path d="M8.5 14.5l2 2 4-4"/>'),
    'search': ico('<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>'),
    'nodes': ico('<circle cx="12" cy="5" r="2.2"/><circle cx="5" cy="18" r="2.2"/><circle cx="19" cy="18" r="2.2"/><path d="M11 7l-5 9M13 7l5 9M7.2 18h9.6"/>'),
    'plug': ico('<path d="M9 3v5M15 3v5"/><path d="M6 8h12v3a6 6 0 0 1-12 0V8z"/><path d="M12 17v4"/>'),
    'check': ico('<circle cx="12" cy="12" r="9"/><path d="M8 12.3l2.6 2.6L16 9.5"/>'),
    'bolt': ico('<path d="M13 2L4 14h7l-1 8 9-12h-7l1-8z"/>'),
    'doc': ico('<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>'),
    'approve': ico('<circle cx="10" cy="8" r="3.5"/><path d="M3.5 20c0-3.6 2.9-6.5 6.5-6.5 1.3 0 2.5.4 3.5 1"/><path d="M15 18l2 2 4-4.5"/>'),
    'db': ico('<ellipse cx="12" cy="5.5" rx="7" ry="2.5"/><path d="M5 5.5v13c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-13"/><path d="M5 12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5"/>'),
    'filter': ico('<path d="M4 5h16l-6 7.5V19l-4 2v-8.5L4 5z"/>'),
    'chart': ico('<path d="M4 20V4"/><path d="M4 20h16"/><path d="M8 16v-4M12 16V8M16 16v-6"/>'),
    'share': ico('<circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="M8.2 10.8l7.6-4.5M8.2 13.2l7.6 4.5"/>'),
    'eye': ico('<path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'),
    'hubspot+salesforce': '<img src="../assets/icons/hubspot.svg" alt="HubSpot"><img src="../assets/icons/salesforce.svg" alt="Salesforce">',
    'claude': '<img src="../assets/icons/claude.svg" alt="Claude">',
    'slack': '<img src="../assets/icons/slack.svg" alt="Slack">',
    'clay+claude': '<img src="../assets/icons/clay.png" alt="Clay"><img src="../assets/icons/claude.svg" alt="Claude">',
}

SERVICES = [
    {
        'slug': 'tam-mapping',
        'course': [0, 64, 0, 64, 0],
        'title': 'TAM <em>mapping</em>',
        'plain_title': 'TAM Mapping',
        'meta': 'TAM mapping for Australian B2B teams. Every account in your market, checked, tiered and in your CRM.',
        'line': 'Every account in your market, checked, tiered and in your CRM.',
        'steps': [
            ('Map the market', 'Account universe', 'globe'),
            ('Research', 'Clay + Claude', 'clay+claude'),
            ('Validate fit', 'Your ideal customer', 'shield'),
            ('Tier', 'Tier 1 to 4', 'layers'),
            ('Keep current', 'Monthly refresh', 'refresh'),
        ],
        'what': 'I pull your CRM records and outside sources into one account list. Every account gets cleaned, enriched and checked against your ideal customer. Then I tier it, find the buyers and load it into your CRM.',
        'who': 'Australian B2B teams that need the right accounts and contacts before outbound, ABM or a new market push can start.',
        'gets': [
            'One clean account list for your market',
            'Accounts tiered 1 to 4, with the reason for each',
            'The buyers at every account, with checked emails',
            'Loaded into your CRM and refreshed monthly',
        ],
        'end': 'Know your market<br>before you <em>sell to it.</em>',
    },
    {
        'slug': 'forward-deployed-gtm-engineering',
        'course': [96, 70, 44, 18, 0],
        'title': 'Forward-deployed<br><em>GTM engineering</em>',
        'plain_title': 'Forward-deployed GTM Engineering',
        'meta': 'Forward-deployed GTM engineering for Australian B2B teams. Your own GTM engineer, without the hire.',
        'line': 'Your own GTM engineer, without the hire. I build the systems your revenue team runs on and keep them running.',
        'steps': [
            ('Audit', 'Find the bottleneck', 'compass'),
            ('Plan', 'First build chosen', 'flag'),
            ('Build', 'On your tools', 'wrench'),
            ('Train', 'Your team runs it', 'users'),
            ('Run', 'Month to month', 'anchor'),
        ],
        'what': 'I work as your GTM engineer on a set scope. I audit your tools, data and processes, pick the first build and ship it on the tools you already use. Then I train your team and keep improving it month to month.',
        'who': 'Australian mid-size B2B teams that need GTM engineering capacity but are not ready to hire a full-time GTM engineer.',
        'gets': [
            'A short audit and a ranked list of what to build',
            'Working systems on your tools, not a strategy deck',
            'Team training, including AI tools like Claude',
            'Month to month, and you own everything I build',
        ],
        'end': 'Your GTM engineer,<br>without the <em>hire.</em>',
    },
    {
        'slug': 'outbound-systems',
        'course': [84, 24, 0, 30, 84],
        'title': 'Outbound <em>systems</em>',
        'plain_title': 'Outbound Systems',
        'meta': 'Outbound systems for Australian B2B teams. Good account data turned into real conversations.',
        'line': 'Good account data turned into real conversations, across email, LinkedIn and phone.',
        'steps': [
            ('Target', 'Your best accounts', 'target'),
            ('Write', 'Messaging per tier', 'pen'),
            ('Send', 'Email and LinkedIn', 'send'),
            ('Route replies', 'To the right rep', 'route'),
            ('Book', 'Meetings in the calendar', 'calendar'),
        ],
        'what': 'I build the outbound system around your best accounts: sending domains, sequences, LinkedIn and reply routing. Interested replies go straight to the right person, with the context they need.',
        'who': 'B2B teams with a clear ideal customer who want a steady flow of conversations without risking their main domain.',
        'gets': [
            'Separate sending domains, set up and warmed',
            'Sequences written for each account tier',
            'Replies sorted and routed to the right rep',
            'Every touch tracked in your CRM',
        ],
        'end': 'Turn your list into<br><em>conversations.</em>',
    },
    {
        'slug': 'crm-build',
        'course': [0, 52, 100, 52, 0],
        'title': 'CRM build<br>and <em>cleanup</em>',
        'plain_title': 'CRM Build and Cleanup',
        'meta': 'CRM build and cleanup for Australian B2B teams. A CRM that matches how your team sells.',
        'line': 'A CRM that matches how your team sells, with data you can trust.',
        'steps': [
            ('Audit', 'Duplicates and gaps', 'search'),
            ('Model', 'Accounts, contacts, deals', 'nodes'),
            ('Build', 'HubSpot or Salesforce', 'hubspot+salesforce'),
            ('Connect', 'Your other tools', 'plug'),
            ('Keep clean', 'Automatic checks', 'check'),
        ],
        'what': 'I audit your CRM, fix the data model and rebuild what does not match how you sell. Then I connect your other tools so data flows in on its own, and set up checks that keep it clean.',
        'who': 'Teams whose CRM nobody trusts, and teams moving to HubSpot or Salesforce for the first time.',
        'gets': [
            'Duplicates merged and gaps filled',
            'Fields, stages and views that match how you sell',
            'Your tools connected, no more copy and paste',
            'Automatic checks that keep the data clean',
        ],
        'end': 'A CRM your team<br>can <em>trust.</em>',
    },
    {
        'slug': 'custom-ai-agents',
        'course': [30, 96, 6, 64, 18],
        'title': 'Custom <em>AI agents</em>',
        'plain_title': 'Custom AI Agents',
        'meta': 'Custom AI agents for Australian B2B teams. The repetitive research and admin, done for you.',
        'line': 'AI agents that do the repetitive research and admin, with a person approving what matters.',
        'steps': [
            ('Trigger', 'A new lead or task', 'bolt'),
            ('Research', 'Claude reads the sources', 'claude'),
            ('Draft', 'Notes, emails or scores', 'doc'),
            ('Approve', 'A person checks it', 'approve'),
            ('Act', 'Into your CRM or Slack', 'slack'),
        ],
        'what': 'I find the repetitive work in your team\'s week and build AI agents to do it. Account research, lead scoring, meeting prep and reply drafts. Each agent runs on your tools, and a person approves anything that goes out.',
        'who': 'Teams that know AI should help, but have no time to work out where, or to build it.',
        'gets': [
            'Agents built for your real tasks, not demos',
            'A person approves anything that goes out',
            'Running in the tools your team already uses',
            'Team training on the agents and on Claude',
        ],
        'end': 'Give your team<br>their <em>time back.</em>',
    },
    {
        'slug': 'live-reporting',
        'course': [0, 18, 70, 34, 100],
        'title': 'Live <em>reporting</em>',
        'plain_title': 'Live Reporting',
        'meta': 'Live reporting for Australian B2B teams. One live dashboard instead of the same report every week.',
        'line': 'One live dashboard instead of the same report rebuilt every week.',
        'steps': [
            ('Sources', 'CRM, sheets and tools', 'db'),
            ('Clean', 'One set of numbers', 'filter'),
            ('Dashboard', 'One live link', 'chart'),
            ('Share', 'Team and clients', 'share'),
            ('Review', 'Weekly check-in', 'eye'),
        ],
        'what': 'I connect your CRM, sheets and tools in one place, clean the numbers and build a dashboard that updates on its own. Your team and your clients open one link instead of waiting for a report.',
        'who': 'Teams and agencies that spend hours every week rebuilding the same reports in Google Sheets.',
        'gets': [
            'One live dashboard, updated automatically',
            'Numbers everyone agrees on',
            'A link you can share with clients',
            'No more weekly report rebuilds',
        ],
        'end': 'Stop building reports.<br>Start <em>reading them.</em>',
    },
]

CHEV = '<svg width="10" height="10" viewBox="0 0 10 10" fill="none"><path d="M2 3.5l3 3 3-3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHK = '<span class="chk"><svg width="12" height="12" viewBox="0 0 12 12" fill="none"><path d="M2.5 6.2l2.3 2.3 4.7-5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'

CHART_CSS = open(os.path.join(ROOT, 'tools', 'chart.css')).read()
CSS = open(os.path.join(ROOT, 'tools', 'service_page.css')).read() + CHART_CSS
JS = open(os.path.join(ROOT, 'tools', 'service_page.js')).read()


def ring():
    """Bearing ring: 48 compass ticks, longer every 30 degrees."""
    ticks = []
    for k in range(48):
        long = k % 4 == 0
        ticks.append('<line x1="50" y1="%s" x2="50" y2="6" transform="rotate(%s 50 50)"/>' % (12 if long else 9, k * 7.5))
    return '<svg class="ring" viewBox="0 0 100 100">' + ''.join(ticks) + '</svg>'


def build(svc, shell):
    shell = shell.replace('// Line colors \u2014 all', '// Line colors: all')
    s = shell.replace('<title>keelGTM | Play Books</title>',
                      '<title>%s | keelGTM</title>\n  <meta name="description" content="%s">' % (svc['plain_title'], svc['meta']))
    s = s.replace('    /* MOBILE */\n    @media (max-width: 768px) {\n      .nav-links { display:none; }',
                  CSS + '\n    /* MOBILE */\n    @media (max-width: 768px) {\n      .nav-links { display:none; }', 1)

    menu = ''.join('            <a href="%s.html"%s>%s</a>\n' % (slug, ' class="current"' if slug == svc['slug'] else '', name)
                   for slug, name in MENU)
    nav = ('      <div class="nav-links">\n        <a href="../index.html">Home</a>\n'
           '        <div class="nav-drop">\n          <button type="button" aria-expanded="false">What I Build ' + CHEV + '</button>\n'
           '          <div class="nav-menu">\n' + menu + '          </div>\n        </div>\n'
           '        <a href="playbook.html">Playbook</a>\n      </div>')
    a = s.index('      <div class="nav-links">')
    b = s.index('</div>', a) + 6
    s = s[:a] + nav + s[b:]

    r = ring()
    points = ''
    for i, (title, sub, icon) in enumerate(svc['steps']):
        points += ('          <div class="wp" style="--dy:%dpx">\n' % svc['course'][i]
                   + '            <div class="wp-mark">' + r + '<span class="wp-core">' + ICONS[icon] + '</span></div>\n'
                   '            <div class="wp-txt"><span class="wp-num">%02d</span><span class="wp-title">%s</span><span class="wp-sub">%s</span></div>\n'
                   '          </div>\n') % (i + 1, title, sub)

    gets = ''.join('        <div class="get-item">' + CHK + '<span>' + g + '</span></div>\n' for g in svc['gets'])
    body = '''  <main class="svc">
    <div class="svc-card">
      <span class="svc-label">What I build</span>
      <div class="svc-head">
        <div>
          <h1>''' + svc['title'] + '''</h1>
          <p class="svc-line">''' + svc['line'] + '''</p>
        </div>
        <a href="https://cal.com/chehan-karunaratne/30min" class="btn-cta" target="_blank">Book a Call &rarr;</a>
      </div>
      <div class="chart" data-auto>
        <svg class="route" aria-hidden="true"><path class="route-plan"/><path class="route-wake"/></svg>
        <img class="vessel" src="../assets/logos/2.svg" alt="" aria-hidden="true">
        <div class="wps">
''' + points + '''        </div>
      </div>
      <div class="svc-cols">
        <div>
          <h2>What I do</h2>
          <p>''' + svc['what'] + '''</p>
        </div>
        <div>
          <h2>Who this is for</h2>
          <p>''' + svc['who'] + '''</p>
        </div>
      </div>
    </div>

    <section class="svc-get">
      <h2>What you <em>get.</em></h2>
      <div class="get-list">
''' + gets + '''      </div>
    </section>

    <section class="svc-end">
      <h2>''' + svc['end'] + '''</h2>
      <a href="https://cal.com/chehan-karunaratne/30min" class="btn-cta" target="_blank">Book a 30 minute call &rarr;</a>
    </section>
  </main>

'''
    a = s.index('  <section class="hero playbook-hero">')
    b = s.index('  <footer>')
    s = s[:a] + body + s[b:]

    a = s.index('    // Hero entrance')
    b = s.index('  </script>', a)
    s = s[:a] + JS + s[b:]
    s = s.replace('</body>', '  <script src="../assets/js/keel-chart.js"></script>\n</body>', 1)
    return s


def main():
    shell = open(os.path.join(ROOT, 'pages', 'playbook.html')).read()
    for svc in SERVICES:
        out = os.path.join(ROOT, 'pages', svc['slug'] + '.html')
        open(out, 'w').write(build(svc, shell))
        print('wrote', os.path.relpath(out, ROOT))


if __name__ == '__main__':
    main()
