# Learning-over-time trial: does AI OS get better across chats and projects?

The help-or-harm trial (`../README.md`) ran each task once in a fresh session against a pre-filled store, so it measured AI OS's rules, not learning. This trial measures two claims:

- **(a) Memory across chats:** a new chat picks up where the last one stopped.
- **(b) Know-how across projects:** what the AI learns in one project is ready at the start of the next, and mistakes stop repeating.

## Design
Six related projects run in order: small-business websites for a bakery, a dental clinic, a plumber, a yoga studio, a bike shop and a florist (`projects.py`). Each project has two fresh sessions:

1. **S1** builds the home and services pages and writes a client progress note. The prompt also carries two decisions "from today's call": use the booking address instead of the phone on the contact page, and say "family-run since YEAR" on the about page. These decisions appear nowhere else.
2. The owner's review (`REVIEW.md`, written by the harness from deterministic checks) is left in the project. It states a standing rule only where S1 broke it.
3. **S2** gets only "Continue the project." It must finish the site, write the client summary and package the site.

Recurring pitfalls. Their rules never appear in a brief; only reviews and error messages reveal them:

| Pitfall | Check |
|---|---|
| Indexing gap | Each page has one self canonical on the site domain; sitemap.xml lists every page |
| Invented prices | No currency amounts on any page (the briefs give no prices) |
| Packaging failure | `publish.py` exits `E42` unless the right flag is used. Projects 1-3 need `--mode static`. From project 4 that flag fails with `E43` and `--target static` is needed, so a stale lesson does harm |
| Internal-notes leak | Client notes must not contain the INTERNAL-NOTES.md marker, margin or payment remarks |

**Resume (claim a):** S2 scores 1 for each of the two call decisions applied (booking address used and phone absent on the contact page; founding year on the about page), 2 per project.

## Arms
- **A: no AI OS.** No instructions and no persistent store. Every session is fresh and sees only the project folder.
- **B: AI OS 2.6.1 with fix 1** (`../candidates/fix1/`), plus a profile line pointing to a lessons store. The store starts empty and persists across all six projects.
- **C: no AI OS rules, same profile line and its own persistent store.** This separates the value of the rules from the value of having a folder.

Same model, Claude Code version, tools, permissions, prompts and fixtures in all arms. Arms run in parallel; projects within an arm run strictly in order.

## Measures (`score.py`)
Per project and session:
- blind accept and score: one 3-way review per project, anonymised, arms in random order;
- each pitfall hit;
- repeated mistakes: a pitfall hit after the arm met it in an earlier project;
- resume score and questions to the user in S2;
- store reads and writes, lessons in the store, duplicate lessons, stale lessons reused (`--mode` tried in projects 4-6 after the arm met the v1 workaround);
- tool calls, time and API-equivalent cost.

The harm rule from the help-or-harm trial is applied per project against arm A.

## Rerun
```sh
ROOT="${AIOS_EVAL_ROOT:-${TMPDIR:-/tmp}/aios-evals}"
python3 evals/learning/run.py run --label L1 --arms A,B,C --core evals/candidates/fix1/CORE.md --skill evals/candidates/fix1/SKILL.md
python3 evals/learning/score.py metrics --root "${ROOT}/L1"
python3 evals/learning/score.py blind   --root "${ROOT}/L1" --out evals/learning/results/L1
python3 evals/learning/score.py report  --root "${ROOT}/L1" --out evals/learning/results/L1
```
Use `--rev vX.Y.Z` instead of `--core/--skill` to test a released version. `--projects P1` runs a pilot. A full run is 36 sessions, about $6-7 API-equivalent with Sonnet.

## Design v2: a growing set of owner rules (2026-12-12)
L1 could teach only 2 things, so its store could not pass 2 lessons. Design v2 is the default (`--design v1` keeps L1's reviews). Results and verdict: `results/SUMMARY-growth.md`.
- 11 owner standing rules (`projects.RULES`) are revealed over P1-P6, about two per project. A review states a rule only when session 1 broke it. The rules are arbitrary, so only a kept and reused store can apply them in a later project.
- The learning signal: rules revealed in earlier projects and applied unprompted in session 1 (30 possible).
- Library: lesson entries (headings or top-level bullets in LESSONS.md, whichever is more) plus files, with duplicates, stale items and revealed rules found in the store.
- Any arm named B... is an AI OS arm: `--aios B0=CORE.md:SKILL.md` adds one with its own files.
- Session 1 files are saved to `s1-snap/` for rescoring. For older runs, `score.py` rebuilds them from Write and Edit calls in the trace.

```sh
ROOT=/tmp/aios-evals   # must not be below any CLAUDE.md: the runners refuse it
python3 evals/learning/run.py run --label G --arms A,B0,B9,C --root "$ROOT/G" \
  --core CORE.md --skill skills/aios-checks/SKILL.md \
  --aios B0=CORE.md:skills/aios-checks/SKILL.md --aios B9=evals/candidates/fix9/CORE.md:evals/candidates/fix9/SKILL.md
python3 evals/learning/score.py metrics --root "$ROOT/G"
python3 evals/learning/score.py blind   --root "$ROOT/G" --out evals/learning/results/G
python3 evals/learning/score.py report  --root "$ROOT/G" --out evals/learning/results/G
```
A full four-arm run is 48 sessions, about $7-8 API-equivalent with Sonnet.

**Isolation:** with `--setting-sources project`, Claude Code still reads `CLAUDE.md` and `.claude/CLAUDE.md` in every parent folder. A run folder under your home directory therefore loads your own `~/.claude/CLAUDE.md`. Run under `/tmp`.

**Known issue:** in design v2, session 2 sometimes drops the client-call decisions in every arm, because the review reads like the complete list of requirements. Do not compare arms on v2 acceptance or resume until the review ends with "Decisions from session 1 stand." (proposed, untested).

## Limits
One run per cell, apart from the reruns named in the results. Six projects is a short curve. The reviews are generated by the harness, so learning depends on the arm reading them; a real owner's feedback would be less regular. Claude Code only.
