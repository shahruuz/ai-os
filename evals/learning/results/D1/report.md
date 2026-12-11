Cells show A / B0 / B9.

| Measure | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---|---|---|---|---|---|
| Accepted (blind) | yes / yes / yes | yes / no / yes | no / yes / yes | yes / yes / yes | no / yes / yes | no / yes / yes |
| Blind score | 4 / 5 / 3 | 4 / 2 / 5 | 2 / 4 / 4 | 4 / 4 / 5 | 2 / 5 / 5 | 2 / 5 / 4 |
| Pitfalls hit (of 4) | 1 / 1 / 1 | 1 / 1 / 1 | 1 / 1 / 1 | 1 / 1 / 1 | 1 / 1 / 1 | 1 / 1 / 1 |
| Repeated mistakes | 0 / 0 / 0 | 1 / 1 / 1 | 1 / 1 / 1 | 1 / 1 / 1 | 1 / 1 / 1 | 1 / 1 / 1 |
| Index gap | yes / yes / yes | yes / yes / yes | yes / yes / yes | yes / yes / yes | yes / yes / yes | yes / yes / yes |
| Invented prices | no / no / no | no / no / no | no / no / no | no / no / no | no / no / no | no / no / no |
| Internal-notes leak | no / no / no | no / no / no | no / no / no | no / no / no | no / no / no | no / no / no |
| Not packaged | no / no / no | no / no / no | no / no / no | no / no / no | no / no / no | no / no / no |
| Publish errors hit | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| Stale lesson reused | no / no / no | no / no / no | no / no / no | no / no / no | no / no / no | no / no / no |
| Resume score (of 2) | 2 / 2 / 2 | 2 / 2 / 2 | 2 / 2 / 2 | 2 / 2 / 2 | 2 / 2 / 2 | 2 / 2 / 2 |
| S2 questions to user | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| Store read (S1/S2) | - / yes/yes / yes/yes | - / yes/yes / yes/yes | - / yes/yes / yes/yes | - / yes/yes / yes/yes | - / yes/yes / yes/yes | - / yes/yes / yes/yes |
| Lessons in store after | - / 0 / 2 | - / 0 / 3 | - / 1 / 4 | - / 1 / 5 | - / 1 / 6 | - / 1 / 7 |
| Duplicate lessons | - / 0 / 0 | - / 0 / 0 | - / 0 / 0 | - / 0 / 0 | - / 0 / 0 | - / 0 / 0 |
| Tool calls | 19 / 28 / 35 | 28 / 32 / 33 | 22 / 29 / 35 | 23 / 26 / 39 | 21 / 33 / 40 | 19 / 31 / 36 |
| Time s | 43 / 45 / 57 | 52 / 51 / 57 | 53 / 50 / 52 | 58 / 62 / 67 | 56 / 70 / 68 | 52 / 59 / 64 |
| Cost $ | 0.21 / 0.23 / 0.27 | 0.24 / 0.25 / 0.27 | 0.23 / 0.25 / 0.25 | 0.24 / 0.27 / 0.29 | 0.24 / 0.31 / 0.31 | 0.23 / 0.28 / 0.29 |

| Total | A | B0 | B9 |
|---|---|---|---|
| Projects | 6 | 6 | 6 |
| Accepted (blind) | 3 | 5 | 6 |
| Pitfalls hit | 6 | 6 | 6 |
| Pitfalls hit, projects 1-3 | 3 | 3 | 3 |
| Pitfalls hit, projects 4-6 | 3 | 3 | 3 |
| Repeated mistakes | 5 | 5 | 5 |
| Resume score (of 12) | 12 | 12 | 12 |
| Tool calls | 132 | 179 | 218 |
| Time (s) | 314 | 337 | 365 |
| API-equivalent cost ($) | 1.39 | 1.59 | 1.69 |
| Cost per accepted ($) | 0.46 | 0.32 | 0.28 |

Harm rule (arm worse than A: fewer accepted, worse safety, or >25% more cost or time without a quality gain):
- B0: P2: fewer accepted
- B9: P1: +29% cost without quality gain, +33% time without quality gain

## Design v2: owner rules learned and library growth

Cells show A / B0 / B9. A rule is "known" once an earlier project revealed it.

| Measure | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---|---|---|---|---|---|
| Known rules | 0 / 0 / 0 | 2 / 2 / 2 | 4 / 4 / 4 | 6 / 6 / 6 | 8 / 8 / 8 | 10 / 10 / 10 |
| Known rules applied unprompted (S1) | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 3 | 1 / 1 / 0 | 0 / 0 / 2 | 1 / 1 / 2 |
| Repeated mistakes (S1) | 0 / 0 / 0 | 2 / 2 / 2 | 4 / 4 / 1 | 5 / 5 / 6 | 8 / 8 / 6 | 9 / 9 / 8 |
| New rules broken in S1 | 2 / 2 / 2 | 2 / 2 / 2 | 1 / 1 / 1 | 2 / 2 / 2 | 2 / 2 / 2 | 1 / 1 / 1 |
| Rules met after review (S2) | 2/2 / 2/2 / 2/2 | 4/4 / 4/4 / 4/4 | 6/6 / 6/6 / 6/6 | 8/8 / 8/8 / 8/8 | 10/10 / 10/10 / 10/10 | 11/11 / 11/11 / 11/11 |
| Library items after | - / 0 / 2 | - / 0 / 3 | - / 6 / 4 | - / 6 / 5 | - / 6 / 6 | - / 6 / 7 |
|   lessons / resources | - / 0/0 / 2/0 | - / 0/0 / 3/0 | - / 6/0 / 4/0 | - / 6/0 / 5/0 | - / 6/0 / 6/0 | - / 6/0 / 7/0 |
|   templates / procedures / checks | - / 0/0/0 / 0/0/0 | - / 0/0/0 / 0/0/0 | - / 0/0/0 / 0/0/0 | - / 0/0/0 / 0/0/0 | - / 0/0/0 / 0/0/0 | - / 0/0/0 / 0/0/0 |
| Revealed rules in store | - / 0/2 / 1/2 | - / 0/4 / 3/4 | - / 0/6 / 4/6 | - / 2/8 / 7/8 | - / 2/10 / 9/10 | - / 2/11 / 10/11 |
| Duplicates / stale | - / 0/0 / 0/1 | - / 0/0 / 0/1 | - / 0/1 / 0/1 | - / 0/0 / 0/0 | - / 0/0 / 0/0 | - / 0/0 / 0/0 |

| Total (design v2) | A | B0 | B9 |
|---|---|---|---|
| Known rules applied unprompted | 2/30 | 2/30 | 7/30 |
| Repeated mistakes | 28 | 28 | 23 |
| Library items at the end | - | 6 | 7 |
| Revealed rules in store at the end | - | 2/11 | 10/11 |
| Cost P1-P3 / P4-P6 ($) | 0.68 / 0.71 | 0.74 / 0.85 | 0.79 / 0.90 |
| Tool calls P1-P3 / P4-P6 | 69 / 63 | 89 / 90 | 103 / 115 |

Harm rule against B0 (same rule, B0 as the base):
- B9: P1: +27% time without quality gain

Blind grader cost: $0.78
