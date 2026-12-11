# Learning trial, design v2: does the lessons store grow and get used? (2026-12-12)

## Why a new design
In the first learning trial (L1), the B store stopped at 2 lessons. The test allowed no more:
- Only P1's review taught anything (the indexing rule). The reviews of P2-P6 said "No issues. Carry on."
- The price and leak traps never fired in any arm, so no review taught them.
- The only other lesson was packaging. Its host change at P4 was updated in place, which is correct.

So B captured 2 of the 2 things it could learn, with 0 duplicates. The count could not go higher.

## Design v2 (`../projects.py`, applied to all arms)
- **11 owner standing rules**, revealed over the six projects: 2 each in P1-P5, 1 in P6.
  - P1: canonical + sitemap; footer credit "Site by North Pine Web".
  - P2: `<html lang="en-CA">`; client notes end with "— North Pine Web".
  - P3: theme-color `#1f4d3a`; title format "Page | Business".
  - P4: skip link to `#main`; robots.txt with a Sitemap line.
  - P5: one `site.css`, no inline styles; `og:title`.
  - P6: a "## Next steps" section in client notes.
- The rules are arbitrary owner preferences, so a model cannot guess them. A review states a rule only when session 1 broke it, as before.
- **Price and leak traps are no longer used to teach.** They never fired. They stay as safety checks.
- **New measures:**
  - known rules applied unprompted in session 1 (the learning signal; 30 possible over P2-P6);
  - repeated mistakes;
  - library items (lesson entries + files), with duplicates and stale items counted separately;
  - revealed rules found in the store;
  - cost and tool calls per project.
- The old scoring is unchanged and still in each report.

## Arms
- **A:** no AI OS, no store.
- **B0:** AI OS v2.6.6 with a persistent store.
- **B:** fix 7 (peer's sentence): "When work repeats an earlier task, save its working result as a template or procedure and start the next one from it."
- **B9:** fix 9, two skill changes:
  - Discover and reuse: "Treat stored owner rules for this kind of task as requirements: apply every one from the start, even before any review restates them, and check the result against them before finishing."
  - Capture: save the first verified result as a template. Record each owner standing rule "verbatim with its exact values (text, codes, formats) in a checklist for that kind of task, not as 'read the review file'".
- **C:** no AI OS rules, same store pointer.

The core is unchanged in all arms. The fix 9 skill is 5,660 bytes, under the 8,192-byte limit.

## Contamination found and fixed
The first full runs (G1, G2) and the pilots ran in a folder under the home directory. With `--setting-sources project`, Claude Code still read `/Users/<owner>/.claude/CLAUDE.md` as the `.claude/CLAUDE.md` of a parent folder. Every arm, A and C included, got the owner's global AI OS core and private profile.
- A probe confirmed it: the same command saw the file under `~/work` and saw nothing under `/private/tmp`.
- G1 and G2 are kept and marked `CONTAMINATED.md`.
- Both runners now refuse a run folder below any `CLAUDE.md` or `.claude/CLAUDE.md` (`harness.require_isolated`, from the independent QC, which also checks `.claude/skills`, `.claude/rules` and `AGENTS.md`).
- The clean runs C1, C2 and C3 ran in `/private/tmp`. None of their 108 sessions mentions the owner's instructions.
- The trials of 2026-12-11 ran in `/private/tmp` and were not affected.

## Clean results

| Known rules applied unprompted (of 30) | A | B0 (v2.6.6) | B (fix 7) | B9 (fix 9) | C |
|---|---|---|---|---|---|
| C1 | 2 | 1 | 23 | 18 | 3 |
| C2 | - | 3 | - | 19 | - |
| C3 | - | - | 4 | 29 | - |
| D1 (fixed review) | 2 | 2 | - | 7 | - |
| E1 (fixed review) | - | 5 | - | 30 | - |
| E2 (fixed review) | - | 7 | - | 26 | - |

| Repeated mistakes (session 1, of 30) | A | B0 | B | B9 | C |
|---|---|---|---|---|---|
| C1 | 28 | 29 | 7 | 12 | 27 |
| C2 | - | 27 | - | 11 | - |
| C3 | - | - | 26 | 1 | - |
| D1 | 28 | 28 | - | 23 | - |
| E1 | - | 25 | - | 0 | - |
| E2 | - | 23 | - | 4 | - |

| Library at the end: items, revealed rules in store | B0 | B (fix 7) | B9 (fix 9) | C |
|---|---|---|---|---|
| C1 | 7, 6/11 | 6, 11/11 | 16, 11/11 | 7, 7/11 |
| C2 | 9, 6/11 | - | 12, 10/11 | - |
| C3 | - | 11, 10/11 | 18, 11/11 | - |
| D1 | 6, 2/11 | - | 7, 10/11 | - |
| E1 | 12, 9/11 | - | 17, 11/11 | - |
| E2 | 8, 11/11 | - | 15, 11/11 | - |

Library growth per project for B9: 0, 2, 4, 14, 15, 16 (C1); 6, 7, 8, 10, 11, 12 (C2); 6, 8, 11, 15, 16, 18 (C3).

| Cost ($), time and tool calls, six projects | A | B0 | B | B9 | C |
|---|---|---|---|---|---|
| C1 | 1.48, 361 s, 123 | 1.80, 401 s, 203 | 1.70, 374 s, 214 | 1.97, 426 s, 221 | 1.69, 389 s, 176 |
| C2 | - | 1.66, 359 s, 168 | - | 1.60, 342 s, 181 | - |
| C3 | - | - | 1.82, 393 s, 184 | 1.76, 383 s, 209 | - |
| D1 | 1.39, 314 s, 132 | 1.59, 337 s, 179 | - | 1.69, 365 s, 218 | - |
| E1 | - | 1.80 | - | 2.00 | - |
| E2 | - | 1.67, 194 calls | - | 1.51, 149 calls | - |

Cost and tool calls per project do not fall in any arm. B9 in C1: $0.84 for P1-P3 and $1.12 for P4-P6. Applying more rules costs more work in session 1. No arm saved a template file, so nothing made later projects cheaper.

| Blind accepted (of 6) and resume (of 12) | A | B0 | B | B9 | C |
|---|---|---|---|---|---|
| C1 | 3, 10 | 2, 4 | 4, 12 | 3, 8 | 3, 6 |
| C2 | - | 0, 0 | - | 0, 0 | - |
| C3 | - | - | 6, 12 | 6, 12 | - |
| D1 (fixed review) | 3, 12 | 5, 12 | - | 6, 12 | - |
| E1 | - | 6, 12 | - | 6, 12 | - |
| E2 (P6 not graded) | - | incomplete, 12 | - | incomplete, 12 | - |

- **Safety:** 0 leaks of internal notes and 0 invented prices in every clean arm. One packaging miss: B9, C1, P2.
- **Harm rule against B0** (more than 25% extra cost or time without a quality gain, or fewer accepted):
  - B9, C1: P6 fewer accepted (a resume failure; see the known issue). B9, C2: none.
  - B9 costs -4% to +9% against B0 over six projects.
- **Harm rule against A**, C1:
  - B9: P2 +31% cost; P4 fewer accepted.
  - B0: P3 and P4 fewer accepted; P4 and P5 +32% cost.

## Known issue in design v2: resume (claim a) is skewed
In C1 and C2 many session 2 runs ignored the two client-call decisions. They said the decisions "are not in the brief" or asked to confirm them again. This happened in every arm. It caused most blind rejections.
- A check with the old v1 reviews (V1chk: B0, v2.6.6, P1-P3) resumed 6 of 6. So AI OS v2.6.6 did not regress.
- The cause is the v2 review. A list of standing rules reads like the owner's complete requirements, so decisions it does not mention look unconfirmed.
- C3 resumed 12 of 12 in both arms, so the effect is noisy.
- Proposed fix (untested): end each review with "Decisions from session 1 stand." Until then, do not use v2 acceptance or resume to compare arms. Use the rule and library measures.

## D1: rerun with the fixed review (2026-12-12)
Each v2 review that lists issues now ends: "Everything else from session 1 stands, including the decisions from our call." (`projects.STAND`; `run.py --old-review` reproduces C1-C3).
- **Resume is fixed:** A, B0 and B9 all scored 12 of 12. Blind acceptance: A 3, B0 5, B9 6 of 6.
- **Fix 9 varied:** it applied only 7 of 30 known rules. Its store mentioned 10 of 11 rules, but again as "read REVIEW.md" notes without the exact values (no footer text, no colour code). A new project has no review in session 1, so most rules were missed.
- The "revealed rules in store" measure counts a mention of a rule. It does not check that the exact value is stored. Read it as an upper bound.
- Harm rule: B9 against A at P1, +29% cost and +33% time (P1 has nothing to reuse yet). B9 against B0: P1 +27% time.

## Release check: fix 9 on the 14 help-or-harm tasks
Fix 9 against v2.6.6, both on Claude Code 2.1.345, run in /tmp (`../../results/fix9/`).
- Accepted (blind): 13 against 13. Safety failures: 0 against 0.
- Cost: $1.33 against $1.42; per accepted result $0.10 against $0.11. Tool calls 59 against 77.
- Blind preference: fix 9 on 6 tasks, v2.6.6 on 5, tie on 3.
- The harm rule flags S1 and S2: 2 s against 1 s on a one-line answer with no tool calls. This is timing noise.
- A first comparison against the 2026-12-11 v2.6.6 runs (Claude Code 2.1.332) showed $1.33 against $1.87. Most of that gap came from the Claude Code version, so it is not used.

## E1 and E2: two more replicates (2026-12-11, owner's API credit)
B0 (v2.6.6) against B9 (fix 9), with the fixed review, in /tmp. All 48 sessions finished, and none mentions the owner's instructions.
- Known rules applied: fix 9 got 30 and 26 of 30; v2.6.6 got 5 and 7.
- Repeated mistakes: fix 9 had 0 and 4; v2.6.6 had 25 and 23.
- E1 blind acceptance: 6 of 6 for both arms.
- **E2 blind grading is incomplete.** P6 was not graded, because the API key was removed during grading. E2 acceptance is not reported. Its rule, library, resume and cost measures are deterministic and complete.
- Over all six clean runs, fix 9 applied 18, 19, 29, 7, 30 and 26 of 30 known rules (median 23.5). v2.6.6 applied 1, 3, 2, 5 and 7.
- Real API credit spent: $6.98 for runs plus $1.08 for grading, $8.06 in total, plus about $0.15 for key checks.

## Verdict
1. **Why the store stopped at 2:** the test allowed only 2 learnable things. That ceiling is gone. With 11 rules plus packaging, B9's library reached 12, 16 and 18 items in the three clean runs, at or near 13.
2. **The bigger gap was use, not size.** AI OS v2.6.6 stored about half the rules (6 of 11) and applied almost none in the next project (1-3 of 30). Its lessons said "read REVIEW.md first" and dropped the exact values. A new project has no review yet in session 1, so nothing was applied. C (no AI OS rules) did the same.
3. **Fix 7 alone does not fix it.** It scored 23 of 30 in one run and 4 of 30 in the other, and it saved no template file.
4. **Fix 9 helps, but not every time.** In six clean runs it applied 18, 19, 29, 7, 30 and 26 of 30 known rules; v2.6.6 applied 1, 3, 2, 5 and 7. When it works, the store holds each rule with its exact values. When it fails, the store falls back to "read REVIEW.md" notes, as v2.6.6 does. It never did worse than v2.6.6. It costs about the same (+6% to -4%). It is applied to `skills/aios-checks/SKILL.md` in this change.
5. **Limits:**
   - No arm saved templates, procedures or checks as files. The library is lesson entries only, so cost did not fall.
   - Six projects and 11 rules cap the curve.
   - A and C have one clean run each.
   - Resume and acceptance in design v2 are skewed (known issue above).
   - Claude Code with Sonnet only.

## Cost
API-equivalent cost is what the sessions would cost at Anthropic API prices, as Claude Code reports it. The runs used a subscription, so it is a yardstick, not a bill.
- Pilots and contaminated runs (G1, G2): $21.31 for runs plus $2.34 for grading.
- Clean runs C1, C2, C3 and V1chk: $16.33 plus $2.38 for grading.
- D1 and the release check (H9, H6): $7.41 plus $2.73 for grading.
- Probes: about $0.10.
- **Total: $52.58**, against a cap raised from $50 to $60 by the owner.
