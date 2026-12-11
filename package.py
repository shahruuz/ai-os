"""Create a deterministic public release from tracked, reviewed public files only."""
from pathlib import Path
import hashlib, zipfile, sys
ROOT=Path(__file__).resolve().parent
FILES=('README.md','CORE.md','VOICE.md','skills/aios-checks/SKILL.md','CHANGELOG.md','LICENSE','update.py','package.py','tests/test_update.py','tests/test_lint.py')
def package(out):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(out/'AIOS.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
        for n in FILES:
            p=ROOT/n; assert p.is_file() and not p.is_symlink() and not any(x.is_symlink() and x.lstat().st_uid!=0 for x in p.parents)
            i=zipfile.ZipInfo(n,(2026,1,1,0,0,0)); i.compress_type=zipfile.ZIP_DEFLATED; i.external_attr=0o100644<<16; z.writestr(i,p.read_bytes())
    h=hashlib.sha256((out/'AIOS.zip').read_bytes()).hexdigest(); (out/'SHA256SUMS.txt').write_text(h+'  AIOS.zip\n'); print(h+'  AIOS.zip')
if __name__=='__main__': package(sys.argv[1])
