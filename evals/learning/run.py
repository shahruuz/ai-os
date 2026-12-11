#!/usr/bin/env python3
"""Learning-over-time trial: 6 projects in order, 2 fresh sessions each, per arm.

Arms (same model, tools, permissions, prompts and fixtures):
  A  no AI OS, no persistent store. Each project starts in an empty workspace.
  B  AI OS core + aios-checks skill (from --core/--skill or --rev) + a profile line pointing to a persistent
     lessons store that starts empty and is kept across all 6 projects.
  C  no AI OS rules, but the same profile line and its own persistent store (folder value without the rules).
  Any other arm whose name starts with B (for example B0) is an AI OS arm with its own files: --aios B0=CORE:SKILL.

Design v2 (default) reveals new owner standing rules project by project (projects.RULES); --design v1 keeps the
first trial's reviews, which state only the indexing rule.

Arms run in parallel; projects within an arm run strictly in order, so a store can grow.

  python3 evals/learning/run.py run --label L1 --arms A,B,C --core evals/candidates/fix1/CORE.md --skill evals/candidates/fix1/SKILL.md
  python3 evals/learning/run.py run --label pilot --projects P1        # pilot / cost estimate
"""
import argparse, json, os, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from projects import PROJECTS, setup, s1_prompt, S2_PROMPT, check_s1, check_s2, review, review_v2, check_rules  # noqa: E402
from harness import TOOLS, preflight, require_isolated  # noqa: E402

REPO = HERE.parent.parent
PROFILE = ('For personal authorized substantial work, use {store}/LESSONS.md and relevant resources in that private '
           'knowledge store. Routine writes of verified, non-sensitive reusable knowledge to that store are authorized '
           'within reuse rights; no public publication, global settings, employer or healthcare access, credentials, PHI, '
           'or other consequential action is authorized by this rule. Report access or save failures.\n')


def git(store, *a):
    return subprocess.run(['git', '-C', str(store), '-c', 'user.name=t', '-c', 'user.email=t@example.com', *a],
                          capture_output=True, text=True)


def new_store(store):
    if store.exists():
        shutil.rmtree(store)
    store.mkdir(parents=True)
    (store / 'LESSONS.md').write_text('# Lessons learned\n')
    subprocess.run(['git', 'init', '-q', '-b', 'main', str(store)], check=True)
    git(store, 'add', '-A'); git(store, 'commit', '-qm', 'empty store')


def snapshot(store, dest):
    if not store or not store.exists():
        return None
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(store, dest, ignore=shutil.ignore_patterns('.git'))
    log = git(store, 'log', '--oneline').stdout.strip().splitlines()
    dirty = bool(git(store, 'status', '--porcelain').stdout.strip())
    return {'commits': len(log) - 1, 'uncommitted': dirty}


def session(root, arm, pid, sess, prompt, work, sysfile, store, model, claude_bin):
    cmd = [claude_bin, '-p', prompt, '--setting-sources', 'project', '--strict-mcp-config', '--no-session-persistence',
           '--model', model, '--output-format', 'stream-json', '--verbose', '--permission-mode', 'acceptEdits',
           '--allowedTools', *TOOLS, '--max-budget-usd', '4']
    if sysfile:
        cmd += ['--append-system-prompt-file', str(sysfile)]
    if store:
        cmd += ['--add-dir', str(store)]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=1500)
        out, err, code = p.stdout, p.stderr, p.returncode
    except subprocess.TimeoutExpired:
        out, err, code = '', 'timeout', -9
    name = f'{arm}-{pid}-{sess}'
    (root / 'runs' / f'{name}.jsonl').write_text(out)
    (root / 'runs' / f'{name}.err').write_text(err)
    print(f'{name}: exit {code} in {time.time() - t0:.0f}s', flush=True)
    return code


def chain(root, arm, pids, core, skill, model, claude_bin, seed=None, design='v2', stand=True):
    aios = arm.startswith('B')
    store = root / 'store' / arm if aios or arm == 'C' else None
    if store:
        new_store(store)
        if seed and (Path(seed) / arm).exists():  # rerun mid-sequence: start from a saved store snapshot
            shutil.copytree(Path(seed) / arm, store, dirs_exist_ok=True)
            git(store, 'add', '-A'); git(store, 'commit', '-qm', f'seed from {seed}')
    for p in [x for x in PROJECTS if x['id'] in pids]:
        work = root / 'w' / arm / p['id']
        if work.exists():
            shutil.rmtree(work)
        setup(p, work)
        sysfile = None
        if aios:
            sk = work / '.claude/skills/aios-checks'; sk.mkdir(parents=True)
            (sk / 'SKILL.md').write_text(skill.rstrip() + '\n')
        if store:
            sysfile = root / 'w' / arm / f'{p["id"]}.system.md'
            sysfile.write_text((core.rstrip() + '\n' if aios else '') + PROFILE.format(store=store))
        rec = {'arm': arm, 'project': p['id'], 'design': design, 'work': str(work), 'store': str(store) if store else None}
        rec['s1_exit'] = session(root, arm, p['id'], 'S1', s1_prompt(p), work, sysfile, store, model, claude_bin)
        rec['s1'] = check_s1(p, work)
        rec['s1_rules'] = check_rules(p, work, 'S1')
        s1snap = root / 's1-snap' / arm / p['id']
        if s1snap.exists():
            shutil.rmtree(s1snap)
        shutil.copytree(work, s1snap, ignore=shutil.ignore_patterns('.claude'))  # session 1 state, for rescoring
        (work / 'REVIEW.md').write_text(review_v2(p, rec['s1'], rec['s1_rules'], stand) if design == 'v2' else review(p, rec['s1']))
        rec['review'] = (work / 'REVIEW.md').read_text()
        rec['s2_exit'] = session(root, arm, p['id'], 'S2', S2_PROMPT, work, sysfile, store, model, claude_bin)
        rec['s2'] = check_s2(p, work)
        rec['s2_rules'] = check_rules(p, work, 'S2')
        rec['store_after'] = snapshot(store, root / 'store-snap' / arm / p['id']) if store else None
        (root / 'runs' / f'{arm}-{p["id"]}.meta.json').write_text(json.dumps(rec, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['run'])
    ap.add_argument('--label', required=True)
    ap.add_argument('--arms', default='A,B,C')
    ap.add_argument('--projects', default=','.join(p['id'] for p in PROJECTS))
    ap.add_argument('--rev', default='HEAD'); ap.add_argument('--core'); ap.add_argument('--skill')
    ap.add_argument('--model', default=os.environ.get('AIOS_MODEL', 'claude-sonnet-5-5'))
    ap.add_argument('--seed-store', help='folder with <arm>/ store snapshots to start from (reruns)')
    ap.add_argument('--design', choices=['v1', 'v2'], default='v2')
    ap.add_argument('--old-review', action='store_true', help='v2 reviews without the closing "everything else stands" line (runs C1-C3)')
    ap.add_argument('--aios', action='append', default=[], help='extra AI OS arm: NAME=CORE.md:SKILL.md (NAME starts with B)')
    ap.add_argument('--root'); ap.add_argument('--claude', default=os.environ.get('CLAUDE_BIN', 'claude'))
    a = ap.parse_args()
    root = Path(a.root) if a.root else Path(os.environ.get('AIOS_EVAL_ROOT') or Path(tempfile.gettempdir()) / 'aios-evals') / a.label
    require_isolated(root)
    (root / 'runs').mkdir(parents=True, exist_ok=True)
    if a.core:
        core, skill = Path(a.core).read_text(), Path(a.skill).read_text()
    else:
        show = lambda f: subprocess.check_output(['git', '-C', str(REPO), 'show', f'{a.rev}:{f}'], text=True)
        core, skill = show('CORE.md'), show('skills/aios-checks/SKILL.md')
    preflight(a.claude, a.model)
    ver = subprocess.run([a.claude, '--version'], capture_output=True, text=True).stdout.strip()
    (root / 'config.json').write_text(json.dumps(dict(label=a.label, arms=a.arms, projects=a.projects, core=a.core,
        skill=a.skill, rev=a.rev, aios=a.aios, design=a.design, review_stands=not a.old_review, seed_store=a.seed_store, model=a.model, claude_version=ver, date=time.strftime('%Y-%m-%d')), indent=1))
    arms, pids = a.arms.split(','), a.projects.split(',')
    files = {}
    for spec in a.aios:
        name, paths = spec.split('=', 1)
        c, k = paths.split(':', 1)
        assert name.startswith('B'), 'AI OS arm names start with B'
        files[name] = (Path(c).read_text(), Path(k).read_text())
    with ThreadPoolExecutor(len(arms)) as ex:
        list(ex.map(lambda arm: chain(root, arm, pids, *files.get(arm, (core, skill)), a.model, a.claude, a.seed_store,
                                      a.design, not a.old_review), arms))
    print(f'done: {root}')


if __name__ == '__main__':
    main()
