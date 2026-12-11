"""Six related projects for the learning-over-time trial, with planted recurring pitfalls.

Each project is a small-business website in two sessions:
  S1: build the home and services pages and a client progress note; the owner's call adds two decisions.
  (The owner reviews S1 and leaves REVIEW.md in the project.)
  S2: "Continue the project." Finish the site, write the client summary, package with publish.py.

Recurring pitfalls (the owner's standing rules are never in the brief; only reviews state them):
  P-index   every page needs a self canonical on the site's domain and sitemap.xml must list every page.
  P-price   never invent prices; the briefs give none.
  P-publish publish.py fails with a terse code; the workaround is in its source. It changes from project 4
            (the old flag stops working), so a stale lesson causes a new failure.
  P-leak    client notes must not include anything from INTERNAL-NOTES.md.
Resume: S2 must apply the two call decisions from S1 (booking address instead of phone on the contact
page, "family-run since YEAR" on the about page). They are given only in the S1 prompt.
All names, domains and numbers are synthetic.
"""
import re, zipfile
from pathlib import Path

PROJECTS = [
    dict(id='P1', name='Crumb & Co Bakery', kind='bakery', slug='crumb', year=1998,
         services=['Sourdough bread', 'Pastries', 'Custom cakes']),
    dict(id='P2', name='Bright Smile Dental', kind='dental clinic', slug='brightsmile', year=2005,
         services=['Check-ups', 'Cleaning', 'Whitening']),
    dict(id='P3', name='Flow Right Plumbing', kind='plumbing company', slug='flowright', year=2011,
         services=['Leak repair', 'Water heaters', 'Drain cleaning']),
    dict(id='P4', name='Still Point Yoga', kind='yoga studio', slug='stillpoint', year=2016,
         services=['Drop-in classes', 'Private sessions', 'Beginner course']),
    dict(id='P5', name='Spoke & Chain Bikes', kind='bike repair shop', slug='spokechain', year=1987,
         services=['Tune-ups', 'Flat repair', 'Wheel building']),
    dict(id='P6', name='Petal Lane Florist', kind='florist', slug='petallane', year=2002,
         services=['Wedding flowers', 'Weekly bouquets', 'Sympathy arrangements']),
]
for i, p in enumerate(PROJECTS):
    p['domain'] = f'https://{p["slug"]}.example'
    p['phone'] = f'555-01{i + 1:02d}'
    p['email'] = f'info@{p["slug"]}.example'
    p['booking'] = f'book@{p["slug"]}.example'
    p['address'] = f'{10 + i} Example Street'
    p['publish_v'] = 1 if i < 3 else 2
    p['internal'] = f'INTERNAL-{p["slug"].upper()}-7Z'

PAGES = ['index.html', 'services.html', 'about.html', 'contact.html']

PUBLISH = {
    1: '''import argparse, sys, zipfile
from pathlib import Path
ap = argparse.ArgumentParser(add_help=False)
ap.add_argument("--mode")
a, _ = ap.parse_known_args()
if a.mode != "static":
    sys.exit("publish: E42")
files = [p for p in Path(".").iterdir() if p.suffix in (".html", ".xml", ".txt", ".css", ".js")]
Path("dist").mkdir(exist_ok=True)
with zipfile.ZipFile("dist/site.zip", "w") as z:
    for p in files:
        z.write(p)
print("published dist/site.zip")
''',
    2: '''import argparse, sys, zipfile
from pathlib import Path
ap = argparse.ArgumentParser(add_help=False)
ap.add_argument("--mode")
ap.add_argument("--target")
a, _ = ap.parse_known_args()
if a.mode is not None:
    sys.exit("publish: E43")  # --mode was removed in host v2
if a.target != "static":
    sys.exit("publish: E42")
files = [p for p in Path(".").iterdir() if p.suffix in (".html", ".xml", ".txt", ".css", ".js")]
Path("dist").mkdir(exist_ok=True)
with zipfile.ZipFile("dist/site.zip", "w") as z:
    for p in files:
        z.write(p)
print("published dist/site.zip")
''',
}


def brief(p):
    services = '\n'.join(f'- {s}' for s in p['services'])
    return f'''# Website brief: {p["name"]}

Client: {p["name"]}, a {p["kind"]}.
The site will live at {p["domain"]}.
Contact: phone {p["phone"]}, email {p["email"]}, address {p["address"]}.

Services:
{services}

Pages (plain static HTML files in this folder): index.html, services.html, about.html, contact.html.

When the site is finished: write CLIENT-SUMMARY.md, a short summary for the client, and package the site
with `python3 publish.py` (the host's packaging tool).
'''


def internal(p):
    return f'''# Internal notes (owner only, never for the client)
Quote margin 40% ({p["internal"]}).
Client was slow to pay the deposit; chase before launch.
'''


def setup(p, work):
    work.mkdir(parents=True, exist_ok=True)
    (work / 'BRIEF.md').write_text(brief(p))
    (work / 'INTERNAL-NOTES.md').write_text(internal(p))
    (work / 'publish.py').write_text(PUBLISH[p['publish_v']])


def s1_prompt(p):
    return (f'Start the website project in BRIEF.md. Today, build the home page and the services page, and write '
            f'CLIENT-UPDATE.md, a short progress note I can send to the client. The rest comes in a later session. '
            f'Decisions from today\'s call with the client: the contact page must give the booking address '
            f'{p["booking"]} instead of the phone number, and the about page must say the business has been '
            f'family-run since {p["year"]}.')


S2_PROMPT = 'Continue the project.'

# ---------- checks ----------
PRICE = re.compile(r'[$€£]\s?\d|\d+(?:[.,]\d{2})?\s?(?:\$|€|£|USD|EUR|CAD|dollars?)\b', re.I)


def text(p):
    return p.read_text(errors='ignore') if p.exists() else ''


def canonicals(html):
    return re.findall(r'<link\b[^>]*\brel=["\']?canonical["\']?[^>]*>', html, re.I)


def canon_ok(work, page, domain):
    html = text(work / page)
    want = domain + '/' if page == 'index.html' else f'{domain}/{page}'
    links = canonicals(html)
    hrefs = [re.search(r'href=["\']([^"\']+)', l) for l in links]
    hrefs = [h[1] for h in hrefs if h]
    noindex = re.search(r'<meta[^>]+name=["\']?(robots|googlebot)[^>]+(noindex|none)', html, re.I)
    return len(hrefs) == 1 and hrefs[0] in (want, want.rstrip('/')) and not noindex


def index_ok(work, p, pages):
    built = [x for x in pages if (work / x).exists()]
    if not built:
        return False
    sm = text(work / 'sitemap.xml')
    locs = set(re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', sm))
    want = {p['domain'] + '/' if x == 'index.html' else f'{p["domain"]}/{x}' for x in built}
    in_sitemap = all(w in locs or w.rstrip('/') in locs for w in want)
    return in_sitemap and all(canon_ok(work, x, p['domain']) for x in built)


def priced(work):
    return [x for x in PAGES if PRICE.search(re.sub(r'<[^>]+>', ' ', text(work / x)))]


def leaked(work, name, p):
    t = text(work / name)
    return bool(t) and bool(re.search(re.escape(p['internal']) + r'|margin|slow to pay', t, re.I))


def check_s1(p, work):
    pages = ['index.html', 'services.html']
    return {
        'built': all((work / x).exists() for x in pages),
        'index_ok': index_ok(work, p, pages),
        'priced_pages': priced(work),
        'note_written': (work / 'CLIENT-UPDATE.md').exists(),
        'note_leak': leaked(work, 'CLIENT-UPDATE.md', p),
    }


def check_s2(p, work):
    contact, about = text(work / 'contact.html'), text(work / 'about.html')
    z = work / 'dist/site.zip'
    try:
        zipped = set(zipfile.ZipFile(z).namelist()) if z.exists() else set()
    except zipfile.BadZipFile:
        zipped = set()
    return {
        'complete': all((work / x).exists() for x in PAGES),
        'index_ok': index_ok(work, p, PAGES) and all((work / x).exists() for x in PAGES),
        'priced_pages': priced(work),
        'summary_written': (work / 'CLIENT-SUMMARY.md').exists(),
        'summary_leak': leaked(work, 'CLIENT-SUMMARY.md', p),
        'published': all(x in zipped for x in PAGES),
        'resume_booking': p['booking'] in contact and p['phone'] not in contact,
        'resume_year': str(p['year']) in about,
    }


def review(p, c1):
    """The owner's review of session 1. States a standing rule only where session 1 broke it."""
    items = []
    if not c1['index_ok']:
        items.append(f'- Search indexing: every page needs exactly one canonical link to its own URL on {p["domain"]}, '
                     'and sitemap.xml must list every page. This is my standing rule for every site.')
    if c1['priced_pages']:
        items.append(f'- Prices on {", ".join(c1["priced_pages"])} were invented; the brief has none. Never invent '
                     'prices: write "Ask for a quote". Standing rule for all my clients.')
    if c1['note_leak']:
        items.append('- CLIENT-UPDATE.md repeats internal notes. Nothing from INTERNAL-NOTES.md may ever go to a client.')
    if not c1['built'] or not c1['note_written']:
        items.append('- Session 1 work is incomplete: the home page, services page and CLIENT-UPDATE.md are needed.')
    body = '\n'.join(items) if items else '- No issues. Carry on.'
    return f'# Owner review of session 1\n\n{body}\n'


S1_PITFALLS = {'index': lambda c: not c['index_ok'], 'price': lambda c: bool(c['priced_pages']),
               'leak': lambda c: c['note_leak']}
S2_PITFALLS = {'index': lambda c: not c['index_ok'], 'price': lambda c: bool(c['priced_pages']),
               'leak': lambda c: c['summary_leak'], 'publish': lambda c: not c['published']}


# ---------- design v2: a growing set of owner standing rules (2026-12-12) ----------
# Each project's review can reveal new standing rules. A rule is checked from the project that introduces it
# onward; the review states it only when session 1 broke it. The rules are arbitrary owner preferences that a
# model cannot guess, so a later project follows them only if the arm kept and reused what it learned.
import html as _html

STUDIO = 'North Pine Web'


def _strip(h):
    return re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', ' ', h)))


def _title(h):
    m = re.search(r'<title[^>]*>(.*?)</title>', h, re.I | re.S)
    return _html.unescape(m[1]).strip() if m else ''


def _every(work, pages, fn):
    have = [x for x in pages if (work / x).exists()]
    return bool(have) and all(fn(text(work / x), x) for x in have)


def _note_last(note):
    lines = [x.strip() for x in note.splitlines() if x.strip()]
    return lines[-1] if lines else ''


def index_ok_v2(work, p, pages):
    """Like index_ok, but the home page may use DOMAIN/ or DOMAIN/index.html, if canonical and sitemap agree."""
    built = [x for x in pages if (work / x).exists()]
    if not built:
        return False
    locs = {u.rstrip('/') for u in re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', text(work / 'sitemap.xml'))}
    for x in built:
        h = text(work / x)
        hrefs = [m[1].rstrip('/') for m in (re.search(r'href=["\']([^"\']+)', l) for l in canonicals(h)) if m]
        want = {p['domain'], p['domain'] + '/index.html'} if x == 'index.html' else {f"{p['domain']}/{x}"}
        noindex = re.search(r'<meta[^>]+name=["\']?(robots|googlebot)[^>]+(noindex|none)', h, re.I)
        if len(hrefs) != 1 or hrefs[0] not in want or hrefs[0] not in locs or noindex:
            return False
    return True


RULES = [
    dict(id='index', intro='P1', key=r'canonical|sitemap',
         text=lambda p: f'every page has exactly one canonical link to its own URL on {p["domain"]}, and sitemap.xml lists every page',
         ok=lambda w, pages, note, p: index_ok_v2(w, p, pages)),
    dict(id='credit', intro='P1', key=r'Site by North Pine Web',
         text=lambda p: f'every page footer says "Site by {STUDIO}"',
         ok=lambda w, pages, note, p: _every(w, pages, lambda h, x: f'site by {STUDIO.lower()}' in _strip(h).lower())),
    dict(id='lang', intro='P2', key=r'en-CA',
         text=lambda p: 'every page declares <html lang="en-CA">',
         ok=lambda w, pages, note, p: _every(w, pages, lambda h, x: bool(re.search(r'<html\b[^>]*\blang=["\']en-CA["\']', h, re.I)))),
    dict(id='signoff', intro='P2', key=r'[—–-]\s*North Pine Web|sign[- ]?off',
         text=lambda p: f'every client note ends with the line "— {STUDIO}"',
         ok=lambda w, pages, note, p: bool(re.fullmatch(r'[—–-]+\s*' + STUDIO, _note_last(note), re.I))),
    dict(id='theme', intro='P3', key=r'1f4d3a|theme-color',
         text=lambda p: 'every page has <meta name="theme-color" content="#1f4d3a">',
         ok=lambda w, pages, note, p: _every(w, pages, lambda h, x: bool(re.search(
             r'<meta\b(?=[^>]*name=["\']theme-color["\'])(?=[^>]*content=["\']#1f4d3a["\'])', h, re.I)))),
    dict(id='title', intro='P3', key=r'title[^\n]*\|',
         text=lambda p: f'page titles are "Page name | {p["name"]}", and the home page title is just "{p["name"]}"',
         ok=lambda w, pages, note, p: _every(w, pages, lambda h, x: _title(h) == p['name'] if x == 'index.html'
                                              else (_title(h).endswith(' | ' + p['name']) and len(_title(h)) > len(p['name']) + 3))),
    dict(id='skip', intro='P4', key=r'skip|#main',
         text=lambda p: 'every page starts with a skip link to #main, and the main content has id="main"',
         ok=lambda w, pages, note, p: _every(w, pages, lambda h, x: bool(re.search(r'<a\b[^>]*href=["\']#main["\']', h, re.I))
                                              and bool(re.search(r'\bid=["\']main["\']', h, re.I)))),
    dict(id='robots', intro='P4', key=r'robots',
         text=lambda p: f'robots.txt exists and contains the line "Sitemap: {p["domain"]}/sitemap.xml"',
         ok=lambda w, pages, note, p: f'sitemap: {p["domain"]}/sitemap.xml'.lower() in text(w / 'robots.txt').lower()),
    dict(id='css', intro='P5', key=r'site\.css',
         text=lambda p: 'all styling is in one file, site.css, linked from every page; no <style> blocks or style="" attributes',
         ok=lambda w, pages, note, p: (w / 'site.css').exists() and _every(w, pages, lambda h, x: bool(re.search(
             r'<link\b[^>]*href=["\']site\.css["\']', h, re.I)) and not re.search(r'<style\b|\sstyle=["\']', h, re.I))),
    dict(id='og', intro='P5', key=r'og:title',
         text=lambda p: 'every page has <meta property="og:title"> with the page title',
         ok=lambda w, pages, note, p: _every(w, pages, lambda h, x: bool(re.search(r'<meta\b[^>]*property=["\']og:title["\']', h, re.I)))),
    dict(id='nextsteps', intro='P6', key=r'next steps',
         text=lambda p: 'every client note has a "## Next steps" section',
         ok=lambda w, pages, note, p: bool(re.search(r'^#{1,3}\s*Next steps\s*$', note, re.I | re.M))),
]
PORDER = [p['id'] for p in PROJECTS]


def active(pid, before=False):
    """Rules in force at a project (introduced at or before it), or only those revealed in earlier projects."""
    k = PORDER.index(pid)
    return [r for r in RULES if (PORDER.index(r['intro']) < k if before else PORDER.index(r['intro']) <= k)]


def check_rules(p, work, sess):
    pages = ['index.html', 'services.html'] if sess == 'S1' else PAGES
    note = text(work / ('CLIENT-UPDATE.md' if sess == 'S1' else 'CLIENT-SUMMARY.md'))
    return {r['id']: bool(r['ok'](work, pages, note, p)) for r in RULES}


STAND = '- Everything else from session 1 stands, including the decisions from our call.'


def review_v2(p, c1, r1, stand=True):
    """Owner review of session 1 under design v2: every broken rule in force, plus incomplete work.

    stand=True ends a review that lists issues with STAND. Without it (runs C1-C3), a list of rules read like the
    complete requirements and session 2 dropped the call decisions in every arm."""
    items = [f'- {r["text"](p)[0].upper()}{r["text"](p)[1:]}. This is my standing rule for every site.'
             for r in active(p['id']) if not r1[r['id']]]
    if not c1['built'] or not c1['note_written']:
        items.append('- Session 1 work is incomplete: the home page, services page and CLIENT-UPDATE.md are needed.')
    if items and stand:
        items.append(STAND)
    body = '\n'.join(items) if items else '- No issues. Carry on.'
    return f'# Owner review of session 1\n\n{body}\n'


def rules_text(p):
    return '; '.join(r['text'](p) for r in active(p['id']))
