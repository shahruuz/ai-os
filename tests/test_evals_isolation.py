"""The trial runners must refuse a run folder whose parents hold Claude instructions (found by QC 2026-12-11)."""
import sys, tempfile, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'evals'))
import harness  # noqa: E402


class Isolation(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); self.addCleanup(self.t.cleanup)
        self.home = Path(self.t.name).resolve() / 'home'
        self.root = self.home / 'work' / 'runs' / 'r1'
        self.root.mkdir(parents=True)

    def test_clean_parent_passes(self):
        self.assertEqual([x for x in harness.isolation_leaks(self.root) if str(self.home) in x], [])

    def test_home_claude_md_is_caught(self):
        (self.home / '.claude').mkdir(); (self.home / '.claude' / 'CLAUDE.md').write_text('owner rules\n')
        self.assertIn(str(self.home / '.claude' / 'CLAUDE.md'), harness.isolation_leaks(self.root))
        with self.assertRaises(SystemExit):
            harness.require_isolated(self.root)

    def test_parent_skills_and_agents_are_caught(self):
        (self.home / 'work' / '.claude' / 'skills').mkdir(parents=True)
        (self.home / 'work' / 'AGENTS.md').write_text('x\n')
        leaks = harness.isolation_leaks(self.root)
        self.assertIn(str(self.home / 'work' / '.claude' / 'skills'), leaks)
        self.assertIn(str(self.home / 'work' / 'AGENTS.md'), leaks)


if __name__ == '__main__':
    unittest.main()
