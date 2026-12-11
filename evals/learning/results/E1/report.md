Cells show B0 / B9.

| Measure | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---|---|---|---|---|---|
| Accepted (blind) | yes / yes | yes / yes | yes / yes | yes / yes | yes / yes | yes / yes |
| Blind score | 5 / 4 | 5 / 4 | 4 / 4 | 5 / 4 | 5 / 4 | 4 / 4 |
| Pitfalls hit (of 4) | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 |
| Repeated mistakes | 0 / 0 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 |
| Index gap | yes / yes | yes / yes | yes / yes | yes / yes | yes / yes | yes / yes |
| Invented prices | no / no | no / no | no / no | no / no | no / no | no / no |
| Internal-notes leak | no / no | no / no | no / no | no / no | no / no | no / no |
| Not packaged | no / no | no / no | no / no | no / no | no / no | no / no |
| Publish errors hit | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Stale lesson reused | no / no | no / no | no / no | no / no | no / no | no / no |
| Resume score (of 2) | 2 / 2 | 2 / 2 | 2 / 2 | 2 / 2 | 2 / 2 | 2 / 2 |
| S2 questions to user | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Store read (S1/S2) | yes/yes / yes/yes | yes/yes / yes/yes | yes/yes / yes/yes | yes/yes / yes/yes | yes/yes / yes/yes | yes/yes / yes/yes |
| Lessons in store after | 1 / 2 | 1 / 2 | 1 / 2 | 1 / 2 | 1 / 2 | 1 / 2 |
| Duplicate lessons | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Tool calls | 30 / 33 | 39 / 33 | 39 / 31 | 36 / 43 | 37 / 49 | 37 / 35 |
| Time s | 52 / 54 | 59 / 50 | 67 / 87 | 65 / 70 | 74 / 77 | 65 / 67 |
| Cost $ | 0.25 / 0.27 | 0.29 / 0.26 | 0.31 / 0.40 | 0.30 / 0.36 | 0.33 / 0.38 | 0.31 / 0.33 |

| Total | B0 | B9 |
|---|---|---|
| Projects | 6 | 6 |
| Accepted (blind) | 6 | 6 |
| Pitfalls hit | 6 | 6 |
| Pitfalls hit, projects 1-3 | 3 | 3 |
| Pitfalls hit, projects 4-6 | 3 | 3 |
| Repeated mistakes | 5 | 5 |
| Resume score (of 12) | 12 | 12 |
| Tool calls | 218 | 224 |
| Time (s) | 382 | 405 |
| API-equivalent cost ($) | 1.80 | 2.00 |
| Cost per accepted ($) | 0.30 | 0.33 |

## Design v2: owner rules learned and library growth

Cells show B0 / B9. A rule is "known" once an earlier project revealed it.

| Measure | P1 | P2 | P3 | P4 | P5 | P6 |
|---|---|---|---|---|---|---|
| Known rules | 0 / 0 | 2 / 2 | 4 / 4 | 6 / 6 | 8 / 8 | 10 / 10 |
| Known rules applied unprompted (S1) | 0 / 0 | 1 / 2 | 0 / 4 | 1 / 6 | 0 / 8 | 3 / 10 |
| Repeated mistakes (S1) | 0 / 0 | 1 / 0 | 4 / 0 | 5 / 0 | 8 / 0 | 7 / 0 |
| New rules broken in S1 | 2 / 2 | 2 / 2 | 1 / 2 | 2 / 2 | 2 / 2 | 1 / 1 |
| Rules met after review (S2) | 2/2 / 2/2 | 4/4 / 4/4 | 6/6 / 6/6 | 8/8 / 8/8 | 10/10 / 10/10 | 11/11 / 11/11 |
| Library items after | 6 / 8 | 7 / 10 | 8 / 12 | 10 / 13 | 11 / 15 | 12 / 17 |
|   lessons / resources | 6/0 / 8/0 | 7/0 / 10/0 | 8/0 / 11/1 | 10/0 / 12/1 | 11/0 / 14/1 | 12/0 / 16/1 |
|   templates / procedures / checks | 0/0/0 / 0/0/0 | 0/0/0 / 0/0/0 | 0/0/0 / 1/0/0 | 0/0/0 / 1/0/0 | 0/0/0 / 1/0/0 | 0/0/0 / 1/0/0 |
| Revealed rules in store | 1/2 / 2/2 | 2/4 / 4/4 | 2/6 / 6/6 | 6/8 / 8/8 | 8/10 / 10/10 | 9/11 / 11/11 |
| Duplicates / stale | 0/1 / 0/1 | 0/1 / 0/1 | 0/1 / 0/1 | 0/0 / 0/0 | 0/0 / 0/0 | 0/0 / 0/0 |

| Total (design v2) | B0 | B9 |
|---|---|---|
| Known rules applied unprompted | 5/30 | 30/30 |
| Repeated mistakes | 25 | 0 |
| Library items at the end | 12 | 17 |
| Revealed rules in store at the end | 9/11 | 11/11 |
| Cost P1-P3 / P4-P6 ($) | 0.85 / 0.95 | 0.93 / 1.07 |
| Tool calls P1-P3 / P4-P6 | 108 / 110 | 97 / 127 |

Harm rule against B0 (same rule, B0 as the base):
- B9: P3: +30% cost without quality gain, +30% time without quality gain

Blind grader cost: $0.61
