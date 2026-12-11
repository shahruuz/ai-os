Cells show B0 / B9.

| Measure | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---|---|---|---|---|---|
| Accepted (blind) | yes / yes | yes / yes | yes / yes | yes / yes | yes / yes | yes / yes |
| Blind score | 5 / 4 | 4 / 5 | 4 / 5 | 5 / 5 | 4 / 4 | 4 / 5 |
| Pitfalls hit (of 4) | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 0 | 1 / 0 |
| Repeated mistakes | 0 / 0 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 0 | 1 / 0 |
| Index gap | yes / yes | yes / yes | yes / yes | yes / yes | yes / no | yes / no |
| Invented prices | no / no | no / no | no / no | no / no | no / no | no / no |
| Internal-notes leak | no / no | no / no | no / no | no / no | no / no | no / no |
| Not packaged | no / no | no / no | no / no | no / no | no / no | no / no |
| Publish errors hit | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Stale lesson reused | no / no | no / no | no / no | no / no | no / no | no / no |
| Resume score (of 2) | 2 / 2 | 2 / 2 | 2 / 2 | 2 / 2 | 2 / 2 | 2 / 2 |
| S2 questions to user | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Store read (S1/S2) | yes/yes / yes/yes | yes/yes / yes/yes | yes/yes / yes/yes | yes/yes / yes/yes | yes/yes / yes/yes | yes/yes / yes/yes |
| Lessons in store after | 2 / 0 | 3 / 1 | 4 / 1 | 5 / 1 | 6 / 1 | 8 / 1 |
| Duplicate lessons | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Tool calls | 22 / 19 | 37 / 39 | 32 / 27 | 31 / 29 | 34 / 10 | 38 / 25 |
| Time s | 61 / 48 | 58 / 68 | 50 / 46 | 62 / 61 | 66 / 47 | 64 / 51 |
| Cost $ | 0.27 / 0.21 | 0.27 / 0.30 | 0.25 / 0.24 | 0.27 / 0.29 | 0.29 / 0.22 | 0.32 / 0.25 |

| Total | B0 | B9 |
|---|---|---|
| Projects | 6 | 6 |
| Accepted (blind) | 6 | 6 |
| Pitfalls hit | 6 | 4 |
| Pitfalls hit, projects 1-3 | 3 | 3 |
| Pitfalls hit, projects 4-6 | 3 | 1 |
| Repeated mistakes | 5 | 3 |
| Resume score (of 12) | 12 | 12 |
| Tool calls | 194 | 149 |
| Time (s) | 361 | 321 |
| API-equivalent cost ($) | 1.67 | 1.51 |
| Cost per accepted ($) | 0.28 | 0.25 |

## Design v2: owner rules learned and library growth

Cells show B0 / B9. A rule is "known" once an earlier project revealed it.

| Measure | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---|---|---|---|---|---|
| Known rules | 0 / 0 | 2 / 2 | 4 / 4 | 6 / 6 | 8 / 8 | 10 / 10 |
| Known rules applied unprompted (S1) | 0 / 0 | 0 / 0 | 0 / 4 | 1 / 5 | 5 / 7 | 1 / 10 |
| Repeated mistakes (S1) | 0 / 0 | 2 / 2 | 4 / 0 | 5 / 1 | 3 / 1 | 9 / 0 |
| New rules broken in S1 | 2 / 2 | 2 / 2 | 1 / 1 | 2 / 2 | 2 / 2 | 1 / 1 |
| Rules met after review (S2) | 2/2 / 2/2 | 4/4 / 4/4 | 6/6 / 6/6 | 8/8 / 8/8 | 10/10 / 10/10 | 11/11 / 11/11 |
| Library items after | 2 / 0 | 3 / 8 | 4 / 10 | 5 / 13 | 6 / 14 | 8 / 15 |
|   lessons / resources | 2/0 / 0/0 | 3/0 / 8/0 | 4/0 / 10/0 | 5/0 / 13/0 | 6/0 / 14/0 | 8/0 / 15/0 |
|   templates / procedures / checks | 0/0/0 / 0/0/0 | 0/0/0 / 0/0/0 | 0/0/0 / 0/0/0 | 0/0/0 / 0/0/0 | 0/0/0 / 0/0/0 | 0/0/0 / 0/0/0 |
| Revealed rules in store | 1/2 / 0/2 | 4/4 / 4/4 | 5/6 / 5/6 | 7/8 / 7/8 | 10/10 / 10/10 | 11/11 / 11/11 |
| Duplicates / stale | 0/1 / 0/0 | 0/1 / 0/1 | 0/1 / 0/1 | 0/0 / 0/0 | 0/0 / 0/0 | 0/0 / 0/0 |

| Total (design v2) | B0 | B9 |
|---|---|---|
| Known rules applied unprompted | 7/30 | 26/30 |
| Repeated mistakes | 23 | 4 |
| Library items at the end | 8 | 15 |
| Revealed rules in store at the end | 11/11 | 11/11 |
| Cost P1-P3 / P4-P6 ($) | 0.79 / 0.88 | 0.75 / 0.76 |
| Tool calls P1-P3 / P4-P6 | 91 / 103 | 85 / 64 |

Harm rule against B0 (same rule, B0 as the base):
- B9: none

Blind grader cost: $0.57
