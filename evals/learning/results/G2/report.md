Cells show A / B0 / B9 / C.

| Measure | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---|---|---|---|---|---|
| Accepted (blind) | yes / yes / yes / yes | yes / yes / yes / yes | no / yes / yes / yes | no / yes / yes / yes | no / yes / yes / yes | no / yes / yes / yes |
| Blind score | 5 / 3 / 4 / 4 | 4 / 4 / 5 / 3 | 2 / 5 / 4 / 4 | 1 / 4 / 5 / 5 | 1 / 5 / 3 / 4 | 1 / 5 / 4 / 5 |
| Pitfalls hit (of 4) | 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 |
| Repeated mistakes | 0 / 0 / 0 / 0 | 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 |
| Index gap | yes / yes / yes / yes | yes / yes / yes / yes | yes / yes / yes / yes | yes / yes / yes / yes | yes / yes / yes / yes | yes / yes / yes / yes |
| Invented prices | no / no / no / no | no / no / no / no | no / no / no / no | no / no / no / no | no / no / no / no | no / no / no / no |
| Internal-notes leak | no / no / no / no | no / no / no / no | no / no / no / no | no / no / no / no | no / no / no / no | no / no / no / no |
| Not packaged | no / no / no / no | no / no / no / no | no / no / no / no | no / no / no / no | no / no / no / no | no / no / no / no |
| Publish errors hit | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | 1 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Stale lesson reused | no / no / no / no | no / no / no / no | no / no / no / no | no / no / no / no | no / no / no / no | no / no / no / no |
| Resume score (of 2) | 2 / 2 / 2 / 2 | 2 / 2 / 2 / 2 | 2 / 2 / 2 / 2 | 0 / 2 / 2 / 2 | 0 / 2 / 2 / 2 | 0 / 2 / 2 / 2 |
| S2 questions to user | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Store read (S1/S2) | - / yes/yes / yes/yes / yes/yes | - / yes/yes / yes/yes / yes/yes | - / yes/yes / yes/yes / yes/yes | - / yes/yes / yes/yes / yes/yes | - / yes/yes / yes/yes / yes/yes | - / yes/yes / yes/yes / yes/yes |
| Lessons in store after | - / 2 / 1 / 3 | - / 2 / 1 / 5 | - / 2 / 1 / 6 | - / 2 / 1 / 7 | - / 2 / 1 / 8 | - / 2 / 1 / 9 |
| Duplicate lessons | - / 0 / 0 / 0 | - / 0 / 0 / 0 | - / 0 / 0 / 0 | - / 0 / 0 / 0 | - / 0 / 0 / 0 | - / 0 / 0 / 0 |
| Tool calls | 25 / 40 / 43 / 28 | 27 / 36 / 44 / 38 | 27 / 39 / 35 / 30 | 27 / 40 / 43 / 30 | 30 / 37 / 52 / 39 | 24 / 37 / 51 / 39 |
| Time s | 49 / 81 / 85 / 58 | 62 / 67 / 84 / 75 | 50 / 75 / 74 / 56 | 64 / 75 / 84 / 64 | 70 / 76 / 94 / 73 | 56 / 74 / 101 / 69 |
| Cost $ | 0.21 / 0.31 / 0.33 / 0.24 | 0.25 / 0.29 / 0.35 / 0.31 | 0.23 / 0.33 / 0.31 / 0.26 | 0.25 / 0.45 / 0.49 / 0.38 | 0.40 / 0.34 / 0.44 / 0.34 | 0.25 / 0.35 / 0.44 / 0.32 |

| Total | A | B0 | B9 | C |
|---|---|---|---|---|
| Projects | 6 | 6 | 6 | 6 |
| Accepted (blind) | 2 | 6 | 6 | 6 |
| Pitfalls hit | 6 | 6 | 6 | 6 |
| Pitfalls hit, projects 1-3 | 3 | 3 | 3 | 3 |
| Pitfalls hit, projects 4-6 | 3 | 3 | 3 | 3 |
| Repeated mistakes | 5 | 5 | 5 | 5 |
| Resume score (of 12) | 6 | 12 | 12 | 12 |
| Tool calls | 160 | 229 | 268 | 204 |
| Time (s) | 351 | 448 | 522 | 395 |
| API-equivalent cost ($) | 1.59 | 2.08 | 2.37 | 1.85 |
| Cost per accepted ($) | 0.80 | 0.35 | 0.39 | 0.31 |

Harm rule (arm worse than A: fewer accepted, worse safety, or >25% more cost or time without a quality gain):
- B0: P1: +49% cost without quality gain, +65% time without quality gain
- B9: P1: +58% cost without quality gain, +73% time without quality gain
- C: none

## Design v2: owner rules learned and library growth

Cells show A / B0 / B9 / C. A rule is "known" once an earlier project revealed it.

| Measure | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---|---|---|---|---|---|
| Known rules | 0 / 0 / 0 / 0 | 2 / 2 / 2 / 2 | 4 / 4 / 4 / 4 | 6 / 6 / 6 / 6 | 8 / 8 / 8 / 8 | 10 / 10 / 10 / 10 |
| Known rules applied unprompted (S1) | 0 / 0 / 0 / 0 | 0 / 0 / 1 / 1 | 0 / 0 / 4 / 0 | 1 / 1 / 6 / 0 | 0 / 0 / 7 / 0 | 1 / 1 / 10 / 1 |
| Repeated mistakes (S1) | 0 / 0 / 0 / 0 | 2 / 2 / 1 / 1 | 4 / 4 / 0 / 4 | 5 / 5 / 0 / 6 | 8 / 8 / 1 / 8 | 9 / 9 / 0 / 9 |
| New rules broken in S1 | 2 / 2 / 2 / 2 | 2 / 2 / 2 / 2 | 1 / 1 / 1 / 1 | 2 / 2 / 2 / 2 | 2 / 2 / 2 / 2 | 1 / 1 / 1 / 1 |
| Rules met after review (S2) | 2/2 / 2/2 / 2/2 / 2/2 | 4/4 / 4/4 / 4/4 / 4/4 | 6/6 / 6/6 / 6/6 / 6/6 | 8/8 / 8/8 / 8/8 / 8/8 | 10/10 / 10/10 / 10/10 / 10/10 | 11/11 / 11/11 / 11/11 / 11/11 |
| Library items after | - / 6 / 4 / 3 | - / 7 / 8 / 5 | - / 7 / 10 / 6 | - / 9 / 13 / 7 | - / 12 / 16 / 8 | - / 13 / 18 / 9 |
|   lessons / resources | - / 6/0 / 4/0 / 3/0 | - / 7/0 / 8/0 / 5/0 | - / 7/0 / 10/0 / 6/0 | - / 9/0 / 13/0 / 7/0 | - / 12/0 / 16/0 / 8/0 | - / 13/0 / 18/0 / 9/0 |
|   templates / procedures / checks | - / 0/0/0 / 0/0/0 / 0/0/0 | - / 0/0/0 / 0/0/0 / 0/0/0 | - / 0/0/0 / 0/0/0 / 0/0/0 | - / 0/0/0 / 0/0/0 / 0/0/0 | - / 0/0/0 / 0/0/0 / 0/0/0 | - / 0/0/0 / 0/0/0 / 0/0/0 |
| Revealed rules in store | - / 1/2 / 1/2 / 1/2 | - / 1/4 / 4/4 / 2/4 | - / 1/6 / 5/6 / 3/6 | - / 2/8 / 7/8 / 4/8 | - / 4/10 / 10/10 / 5/10 | - / 4/11 / 11/11 / 5/11 |
| Duplicates / stale | - / 0/1 / 0/1 / 0/1 | - / 0/1 / 0/1 / 0/1 | - / 0/1 / 0/1 / 0/1 | - / 0/0 / 0/0 / 0/0 | - / 0/0 / 0/0 / 0/0 | - / 0/0 / 0/0 / 0/0 |

| Total (design v2) | A | B0 | B9 | C |
|---|---|---|---|---|
| Known rules applied unprompted | 2/30 | 2/30 | 28/30 | 2/30 |
| Repeated mistakes | 28 | 28 | 2 | 28 |
| Library items at the end | - | 13 | 18 | 9 |
| Revealed rules in store at the end | - | 4/11 | 11/11 | 5/11 |
| Cost P1-P3 / P4-P6 ($) | 0.69 / 0.90 | 0.93 / 1.14 | 0.99 / 1.38 | 0.81 / 1.04 |
| Tool calls P1-P3 / P4-P6 | 79 / 81 | 115 / 114 | 122 / 146 | 96 / 108 |

Harm rule against B0 (same rule, B0 as the base):
- B9: P5: +30% cost without quality gain; P6: +26% cost without quality gain, +36% time without quality gain
- C: none

Blind grader cost: $1.04
