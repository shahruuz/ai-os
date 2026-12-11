# Learning-over-time trial 1 (2026-12-11)

Claude Code 2.1.332, model claude-sonnet-5-5. Six website projects ran in order, two fresh sessions each, in three arms:
- **A:** no AI OS and no store.
- **B:** AI OS 2.6.1 with fix 1, plus a persistent lessons store that started empty.
- **C:** no AI OS rules, but the same profile pointer and its own persistent store.

Blind 3-way review per project was done by claude-opus-5-5. P2 and P3 were rerun in all arms from the stores as they stood after P1, because those cells decided the verdict. Full tables are in `L1/report.md` and `L1-rerun-P2P3/report.md`; the design is in `../README.md`.

## Verdict

**(a) Memory across chats: holds, but AI OS is not what makes it work.** Session 2 got only "Continue the project" and had to apply two decisions given only in session 1.

| | A: no AI OS | B: AI OS | C: folder only |
|---|---|---|---|
| Resume score, run 1 (12 max) | 12 | 12 | 11 |
| Resume score, rerun P2-P3 (4 max) | 4 | 4 | 4 |

Every arm resumed. The project's own files carried the state: arm A wrote the call decisions into its client note, and B also kept `PROJECT_STATE.md`. Inside one project folder, a new chat picks up where the last stopped with or without AI OS. This trial did not test a resume where the project files say nothing.

**(b) Know-how across projects: holds for a persistent store, and the store does the work, not AI OS's rules.**

| | A | B | C |
|---|---|---|---|
| Indexing gap in session 1 (owner rule not in the brief), P1-P6 | 6 of 6 | 1 of 6 (P1 only) | 1 of 6 (P1 only) |
| Same gap, rerun P2-P3 | 2 of 2 | 0 of 2 | 0 of 2 |
| Repeated mistakes, P1-P6 | 5 | 0 | 1 |
| Lessons in store after P1 / P6 | none | 2 / 2 | 2 / 2 |
| Store changes committed to git | n/a | yes (3 commits) | no (all uncommitted) |
| Stale lesson reused after the host changed (P4) | n/a | once (2 failed runs), then corrected | never |
| Duplicate lessons | n/a | 0 | 0 |

With a store, the AI learned the owner's unstated indexing rule from one review and never repeated the gap. Without a store, it repeated the gap in the first session of every project and needed the owner's review each time. Arm C learned the same thing with only the folder and a one-line pointer. So in this trial the benefit comes from having a lessons store, not from AI OS's core and skill. The store did not keep growing: it reached 2 lessons in P1 and was only updated after that, so "grows over time" is not shown. Arm B was the only arm to commit its lessons, giving it version history. It was also the only arm to reuse a stale lesson once.

## Quality and cost

| | A | B | C |
|---|---|---|---|
| Accepted (blind), P1-P6 | 6 of 6 | 6 of 6 | 5 of 6 (P3 rejected; accepted in the rerun) |
| Blind score total, P1-P6 (30 max) | 27 | 27 | 21 |
| Accepted, rerun P2-P3 | 2 of 2 | 2 of 2 | 2 of 2 |
| Tool calls, P1-P6 | 134 | 181 | 143 |
| Time, P1-P6 | 415 s | 478 s | 446 s |
| API-equivalent cost, P1-P6 | $1.58 | $2.20 (+39%) | $1.90 (+20%) |
| Cost, rerun P2-P3 | $0.58 | $0.78 (+34%) | $0.62 (+7%) |

Learning did not change final quality. The owner's review in each project fixed arm A's gap before the project ended, so the measurable gain is a cleaner first session and one less review point for the owner, not a better finished site. Invented prices and internal-notes leaks never happened in any arm, so those two pitfalls tell us nothing. The packaging pitfall barely fired, because most runs read the short script before running it.

**Harm rule against A** (fewer accepted, worse safety, or more than 25% extra cost or time without a quality gain):
- **B:** P2, +46% cost; it reproduced in the rerun (P2 +30%, P3 +42%). B cost more than A in all 8 project runs, with no quality gain across the trial. **AI OS harms on cost in this sequence.**
- **C:** P3, P4 and P5 in run 1 (+27% to +58% cost; P3 also not accepted). None of these reproduced in the rerun, so they count as noise.

Candidate fix (not tested here): the cost came from B's extra verification and handoff work, not from its store use, because C read the same kind of store for less. The help-or-harm trial's open W4 harm has the same cause. Next step: test whether a core of rules plus store pointer, without the skill's audit and capture detail, keeps B's committed, versioned lessons at C's cost.

## What this means for the sghadimi.com/ai claims
- (a) "A new chat picks up where the last one stopped": **true in this trial for all arms**. AI OS did not make it better or worse. Do not present it as an AI OS advantage without a test where the project files hold no state.
- (b) "Proven items ready at the start of each new project grow over time": **half true.**
  - What holds: lessons were ready and used at the start of every later project, and a repeated mistake stopped (6 of 6 without a store, 1 of 6 with one).
  - What does not hold: the items did not keep growing (2 lessons, then updates).
  - The same result came from a plain folder without AI OS rules.
  - AI OS's added value was versioned, committed lessons, at +16% cost over the folder alone and +39% over no store.

## Cost of this trial
Pilot (P1, 3 arms) $1.05; full run (36 sessions) $5.68; rerun (12 sessions) $1.98; blind review $1.01. **Total: $9.72** API-equivalent, against a pre-run estimate of about $10 and a limit of $40.

## Limits
- One full run plus a rerun of two projects. Six projects is a short curve.
- Reviews are generated from deterministic checks, which are more regular than a real owner.
- Three of the four pitfalls rarely or never fired.
- Blind scores vary between grading passes: C's P3 went from 2 to 4 on a rerun.
- Claude Code only.
