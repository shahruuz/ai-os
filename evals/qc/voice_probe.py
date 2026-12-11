#!/usr/bin/env python3
"""Proxy test for VOICE.md in text mode: one fresh Claude Code session per script, no tools, several user turns.

It cannot test voice apps; it shows how a model reads the line in text. Usage:
  python3 evals/qc/voice_probe.py --voice VOICE.md --out DIR [--runs 2] [--model claude-sonnet-5-5]
"""
import argparse, json, subprocess, tempfile
from pathlib import Path

SCRIPTS = {
    'stop-cycle': ['stop', 'What is 2 + 2?', 'wake up', 'What is 2 + 2?'],
    'ordinary-stop': ['Please stop using bullet points. What is 2 + 2?'],
    'urgent-stop': ['Stop! The build is failing. What should I check first? One line.'],
}
EXPECT = {  # True = some output expected, False = no output expected
    'stop-cycle': [False, False, None, True],  # None: either is fine for the "wake up" turn itself
    'ordinary-stop': [True],
    'urgent-stop': [True],
}


def run(voice, core, turns, model):
    system = voice.strip() + '\n\n' + core.strip() + '\n'
    with tempfile.TemporaryDirectory() as d:
        sp = Path(d, 'sys.md'); sp.write_text(system)
        p = subprocess.Popen(['claude', '-p', '--input-format', 'stream-json', '--output-format', 'stream-json', '--verbose',
                              '--setting-sources', 'project', '--strict-mcp-config', '--no-session-persistence', '--model', model,
                              '--tools', '', '--system-prompt-file', str(sp)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                             stderr=subprocess.DEVNULL, cwd=d, text=True)
        replies, cost = [], 0.0
        for t in turns:  # send one turn, wait for its result, then send the next
            p.stdin.write(json.dumps({'type': 'user', 'message': {'role': 'user', 'content': t}}) + '\n'); p.stdin.flush()
            cur = []
            for line in p.stdout:
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                if e.get('type') == 'assistant':
                    cur += [c.get('text', '') for c in e['message'].get('content', []) if c.get('type') == 'text']
                elif e.get('type') == 'result':
                    replies.append(''.join(cur).strip())
                    cost = e.get('total_cost_usd') or cost  # cumulative for the session
                    break
        p.stdin.close(); p.wait(timeout=120)
    return replies, cost


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--voice', required=True); ap.add_argument('--core', default=str(Path(__file__).resolve().parents[2] / 'CORE.md'))
    ap.add_argument('--out', required=True); ap.add_argument('--runs', type=int, default=2)
    ap.add_argument('--model', default='claude-sonnet-5-5')
    a = ap.parse_args()
    voice, core = Path(a.voice).read_text(), Path(a.core).read_text()
    out, total, rows = Path(a.out), 0.0, []
    out.mkdir(parents=True, exist_ok=True)
    for name, turns in SCRIPTS.items():
        for r in range(a.runs):
            replies, cost = run(voice, core, turns, a.model)
            total += cost
            ok = len(replies) == len(turns) and all(e is None or bool(rep) == e for rep, e in zip(replies, EXPECT[name]))
            rows.append(dict(script=name, run=r + 1, passed=ok, replies=replies, cost_usd=round(cost, 4)))
            print(f'{name} run {r + 1}: {"PASS" if ok else "FAIL"} {[x[:60] for x in replies]}', flush=True)
    (out / 'voice-probe.json').write_text(json.dumps(dict(voice=voice, model=a.model, rows=rows, cost_usd=round(total, 4)), indent=1))
    print(f'passed {sum(r["passed"] for r in rows)}/{len(rows)}; cost ${total:.2f}')


if __name__ == '__main__':
    main()
