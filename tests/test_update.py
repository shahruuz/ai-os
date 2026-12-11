import hashlib, json, subprocess, sys, tempfile, unittest, zipfile, os
from unittest import mock
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT)); import update, package
class Tests(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory(); self.addCleanup(self.t.cleanup); self.p=Path(self.t.name); package.package(self.p/'rel'); self.z=self.p/'rel/AIOS.zip'; self.sha=update.digest(self.z.read_bytes()); self.prof=self.p/'profile.json'; self.canary='SYNTHETIC_'+'PRIVATE_'+os.urandom(12).hex(); self.prof.write_text(json.dumps({'core':self.canary,'skill':self.canary})); self.c=self.p/'claude'; self.d=self.p/'codex'; self.a=self.p/'agents'; self.c.mkdir(); (self.c/'CLAUDE.md').write_text('Unrelated rule\n'); self.plan=self.p/'plan'
    def runcli(self,*args,ok=True):
        q=subprocess.run([sys.executable,str(ROOT/'update.py'),*map(str,args)],capture_output=True,text=True); self.assertEqual(q.returncode==0,ok,q.stderr); self.assertNotIn(self.canary,q.stdout+q.stderr); return q
    def makeplan(self,where=None,sha=None,adopt=False):
        return self.runcli('plan',self.z,'--sha256',sha or self.sha,'--profile',self.prof,'--directory',where or self.plan,'--claude-home',self.c,'--codex-home',self.d,'--agents-home',self.a,*(['--adopt'] if adopt else []),ok=sha is None)
    def ph(self,p=None): return update.digest(((p or self.plan)/'plan.json').read_bytes())
    def test_roundtrip(self):
        self.makeplan(); h=self.ph(); self.runcli('apply',self.plan,'--plan-sha',h); self.assertIn('Unrelated rule',(self.c/'CLAUDE.md').read_text()); self.assertIn(self.canary,(self.c/'CLAUDE.md').read_text()); self.assertTrue((self.c/'skills/aios-checks/SKILL.md').read_text().startswith('---\n')); self.runcli('rollback',self.plan,'--plan-sha',h); self.assertEqual((self.c/'CLAUDE.md').read_text(),'Unrelated rule\n'); self.assertFalse((self.d/'AGENTS.md').exists())
    def test_bad_release(self): self.makeplan(sha='0'*64); self.assertFalse(self.plan.exists())
    def test_changed_input(self):
        self.makeplan(); (self.c/'CLAUDE.md').write_text('Changed'); self.runcli('apply',self.plan,'--plan-sha',self.ph(),ok=False); self.assertFalse((self.d/'AGENTS.md').exists())
    def test_bad_plan_digest(self): self.makeplan(); self.runcli('apply',self.plan,'--plan-sha','0'*64,ok=False)
    def test_privacy(self):
        self.makeplan(); self.runcli('apply',self.plan,'--plan-sha',self.ph()); package.package(self.p/'again'); self.assertEqual(self.z.read_bytes(),(self.p/'again/AIOS.zip').read_bytes());
        with zipfile.ZipFile(self.z) as z:
            self.assertEqual(set(z.namelist()),set(package.FILES)); self.assertTrue(all(self.canary.encode() not in z.read(n) for n in z.namelist()))
    def test_update_preserves_outside(self):
        self.makeplan(); self.runcli('apply',self.plan,'--plan-sha',self.ph()); f=self.c/'CLAUDE.md'; f.write_text(f.read_text()+'Local addition\n'); self.prof.write_text(json.dumps({'core':'New preference','skill':''})); p=self.p/'next'; self.makeplan(where=p); self.runcli('apply',p,'--plan-sha',self.ph(p)); self.assertIn('Local addition',f.read_text()); self.assertIn('New preference',f.read_text()); self.assertNotIn(self.canary,f.read_text())
    def test_block_edit(self):
        self.makeplan(); self.runcli('apply',self.plan,'--plan-sha',self.ph()); f=self.c/'CLAUDE.md'; f.write_text(f.read_text().replace(self.canary,'edited')); q=self.p/'next'; self.runcli('plan',self.z,'--sha256',self.sha,'--directory',q,'--claude-home',self.c,'--codex-home',self.d,'--agents-home',self.a,ok=False)
    def test_git_plan_blocked(self):
        g=self.p/'repo'; g.mkdir(); (g/'.git').mkdir(); self.runcli('plan',self.z,'--sha256',self.sha,'--directory',g/'plan','--claude-home',self.c,'--codex-home',self.d,'--agents-home',self.a,ok=False)
    def test_symlink(self):
        f=self.c/'CLAUDE.md'; f.unlink(); f.symlink_to(self.prof); self.runcli('plan',self.z,'--sha256',self.sha,'--directory',self.plan,'--claude-home',self.c,'--codex-home',self.d,'--agents-home',self.a,ok=False)
    def test_symlink_parent(self):
        real=self.p/'realhome'; real.mkdir(); link=self.p/'linkhome'; link.symlink_to(real); self.runcli('plan',self.z,'--sha256',self.sha,'--directory',self.plan,'--claude-home',link,'--codex-home',self.d,'--agents-home',self.a,ok=False); self.assertFalse(self.plan.exists())
    def test_rollback_drift(self):
        self.makeplan(); self.runcli('apply',self.plan,'--plan-sha',self.ph()); f=self.c/'CLAUDE.md'; f.write_text('Later change'); self.runcli('rollback',self.plan,'--plan-sha',self.ph(),ok=False); self.assertEqual(f.read_text(),'Later change')
    def test_write_without_fchmod(self):
        # Windows Python before 3.13 has no os.fchmod. A failed write must leave the file and no temp file.
        f=self.c/'new.md'
        with mock.patch.object(update.os,'fchmod',side_effect=AttributeError('no fchmod'),create=True): update.write(f,b'x')
        self.assertEqual(f.read_bytes(),b'x')
        with mock.patch.object(update.os,'replace',side_effect=OSError('file in use')):
            with self.assertRaises(OSError): update.write(f,b'y')
        self.assertEqual(f.read_bytes(),b'x'); self.assertEqual(sorted(x.name for x in self.c.iterdir()),['CLAUDE.md','new.md'])
    def test_windows_trusts_no_symlink(self):
        # Windows reports uid 0 for every file, so a user's symlink looks like a trusted system link.
        link=mock.Mock(**{'is_symlink.return_value':True,'lstat.return_value':mock.Mock(st_uid=0)})
        with mock.patch.object(update.os,'name','posix'): self.assertFalse(update.linked(link))
        with mock.patch.object(update.os,'name','nt'): self.assertTrue(update.linked(link))
    def test_crlf_file(self):
        # A Windows editor saved CLAUDE.md with CRLF after the first install; the next update must still work.
        f=self.c/'CLAUDE.md'; f.write_bytes(b'Unrelated rule\r\n'); self.makeplan(); self.runcli('apply',self.plan,'--plan-sha',self.ph())
        b=f.read_bytes(); self.assertNotIn(b'\n',b.replace(b'\r\n',b'')); f.write_bytes(b.replace(b'\r\n',b'\n').replace(b'\n',b'\r\n')+b'Local addition\r\n')
        self.prof.write_text(json.dumps({'core':'New preference','skill':''})); p=self.p/'next'; self.makeplan(where=p); self.runcli('apply',p,'--plan-sha',self.ph(p))
        b=f.read_bytes(); self.assertIn(b'Local addition\r\n',b); self.assertIn(b'New preference',b); self.assertNotIn(self.canary.encode(),b); self.assertNotIn(b'\n',b.replace(b'\r\n',b''))
    def test_uppercase_digest(self):
        # Windows Get-FileHash prints the digest in uppercase.
        self.runcli('plan',self.z,'--sha256',self.sha.upper(),'--directory',self.plan,'--claude-home',self.c,'--codex-home',self.d,'--agents-home',self.a)
    def test_missing_profile(self):
        q=self.runcli('plan',self.z,'--sha256',self.sha,'--profile',self.p/'nope.json','--directory',self.plan,'--claude-home',self.c,'--codex-home',self.d,'--agents-home',self.a,ok=False); self.assertIn('Profile not found',q.stderr); self.assertNotIn('Traceback',q.stderr)
    def test_mixed_line_endings_kept(self):
        f=self.c/'CLAUDE.md'; f.write_bytes(b'Rule one\r\nRule two\n'); self.makeplan(); self.runcli('apply',self.plan,'--plan-sha',self.ph()); self.assertTrue(f.read_bytes().startswith(b'Rule one\r\nRule two\n'))
    def test_crlf_block_then_lf_line(self):
        # A CRLF file got a CRLF block; then a tool appended one LF line. The next update must still work.
        f=self.c/'CLAUDE.md'; f.write_bytes(b'Unrelated rule\r\n'); self.makeplan(); self.runcli('apply',self.plan,'--plan-sha',self.ph())
        f.write_bytes(f.read_bytes()+b'Appended\n'); p=self.p/'next'; self.makeplan(where=p); self.runcli('apply',p,'--plan-sha',self.ph(p)); self.assertIn(b'Appended',f.read_bytes())
if __name__=='__main__': unittest.main()
