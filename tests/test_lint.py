"""Deterministic checks for the instruction files: size budget, skill metadata, public-safety markers."""
import re, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ('README.md', 'CORE.md', 'VOICE.md', 'skills/aios-checks/SKILL.md', 'CHANGELOG.md', 'update.py', 'package.py')
# Private or machine-specific markers that must never ship in the public release.
PRIVATE = [r'/Users/', r'shahruuz/R\b', r'LESSONS_LEARNED', r'[\w.+-]+@(?!example\.)[\w-]+\.[a-z]{2,}',
           r'gh[pousr]_[A-Za-z0-9]{20,}', r'sk-[A-Za-z0-9]{20,}', r'AKIA[0-9A-Z]{16}', r'-----BEGIN [A-Z ]*PRIVATE KEY']

class Lint(unittest.TestCase):
    def test_core_budget(self):
        core = (ROOT / 'CORE.md').read_bytes()
        self.assertLessEqual(len(core), 1600, 'CORE.md is always loaded; keep it under 1600 bytes')
        self.assertNotIn(b'<!-- AIOS ', core)

    def test_voice_budget(self):
        voice = (ROOT / 'VOICE.md').read_bytes()
        self.assertLessEqual(len(voice), 200, 'VOICE.md is added to online settings; keep it under 200 bytes')
        self.assertTrue(voice.startswith(b'Voice: ') and voice.endswith(b'\n') and voice.count(b'\n') == 1)

    def test_skill_metadata(self):
        s = (ROOT / 'skills/aios-checks/SKILL.md').read_text()
        m = re.match(r'\A---\nname: aios-checks\ndescription: (.+)\n---\n', s)
        self.assertTrue(m, 'Skill front matter must hold name and description only')
        self.assertLessEqual(len(m[1]), 200)
        self.assertLess(len(s.encode()), 8192)
        self.assertNotIn('<!-- AIOS ', s)

    def test_no_private_markers(self):
        for name in PUBLIC:
            text = (ROOT / name).read_text()
            for pat in PRIVATE:
                self.assertIsNone(re.search(pat, text), f'{name}: private marker {pat}')

if __name__ == '__main__':
    unittest.main()
