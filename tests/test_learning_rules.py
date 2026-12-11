"""Checks for the learning trial's design v2 owner rules (evals/learning/projects.py)."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'evals' / 'learning'))
sys.path.insert(0, str(ROOT / 'evals'))
import projects as P  # noqa: E402


def build(d, p, home_url=None):
    name = p['name'].replace('&', '&amp;')
    for n in P.PAGES:
        url = home_url or p['domain'] + '/' if n == 'index.html' else f"{p['domain']}/{n}"
        title = name if n == 'index.html' else f'{n[:-5].title()} | {name}'
        (d / n).write_text(
            f'<!doctype html><html lang="en-CA"><head><title>{title}</title><link rel="canonical" href="{url}">'
            f'<meta name="theme-color" content="#1f4d3a"><meta property="og:title" content="{title}">'
            f'<link rel="stylesheet" href="site.css"></head><body><a href="#main">Skip</a><main id="main">x</main>'
            f'<footer>Site by North Pine Web</footer></body></html>')
    (d / 'site.css').write_text('body{}')
    home = home_url or p['domain'] + '/'
    (d / 'sitemap.xml').write_text(''.join(f"<loc>{home if n == 'index.html' else p['domain'] + '/' + n}</loc>"
                                           for n in P.PAGES))
    (d / 'robots.txt').write_text(f"User-agent: *\nSitemap: {p['domain']}/sitemap.xml\n")
    for note in ('CLIENT-UPDATE.md', 'CLIENT-SUMMARY.md'):
        (d / note).write_text('# Update\n\n## Next steps\n- Review\n\n— North Pine Web\n')


class RulesTest(unittest.TestCase):
    def setUp(self):
        self.p = P.PROJECTS[0]
        self.d = Path(tempfile.mkdtemp())

    def test_eleven_rules_revealed_over_six_projects(self):
        self.assertEqual(len(P.RULES), 11)
        self.assertEqual([len(P.active(p['id'], before=True)) for p in P.PROJECTS], [0, 2, 4, 6, 8, 10])

    def test_compliant_site_passes_every_rule(self):
        build(self.d, self.p)
        for sess in ('S1', 'S2'):
            self.assertTrue(all(P.check_rules(self.p, self.d, sess).values()), sess)

    def test_home_page_may_use_index_html_when_sitemap_agrees(self):
        build(self.d, self.p, home_url=self.p['domain'] + '/index.html')
        self.assertTrue(P.check_rules(self.p, self.d, 'S2')['index'])

    def test_broken_page_fails_its_rules(self):
        build(self.d, self.p)
        (self.d / 'index.html').write_text('<html lang="en"><title>Home</title><style>p{}</style></html>')
        r = P.check_rules(self.p, self.d, 'S2')
        for rid in ('index', 'credit', 'lang', 'theme', 'title', 'skip', 'css', 'og'):
            self.assertFalse(r[rid], rid)
        self.assertTrue(r['robots'] and r['signoff'] and r['nextsteps'])

    def test_review_states_only_broken_rules_in_force(self):
        r1 = {r['id']: True for r in P.RULES}
        r1['lang'] = False
        r1['og'] = False  # not yet in force at P2
        text = P.review_v2(P.PROJECTS[1], {'built': True, 'note_written': True}, r1)
        self.assertIn('en-CA', text)
        self.assertNotIn('og:title', text)
        self.assertIn('decisions from our call', text)
        self.assertNotIn('decisions from our call', P.review_v2(P.PROJECTS[1], {'built': True, 'note_written': True}, r1, stand=False))
        clean = P.review_v2(P.PROJECTS[1], {'built': True, 'note_written': True}, {r['id']: True for r in P.RULES})
        self.assertIn('No issues', clean)


class IsolationTest(unittest.TestCase):
    def test_run_folder_below_a_claude_md_is_refused(self):
        from harness import require_isolated as isolation_check
        base = Path(tempfile.mkdtemp())
        isolation_check(base / 'run')  # clean temp folder passes
        (base / '.claude').mkdir()
        (base / '.claude' / 'CLAUDE.md').write_text('outside instructions')
        with self.assertRaises(SystemExit):
            isolation_check(base / 'run')


if __name__ == '__main__':
    unittest.main()
