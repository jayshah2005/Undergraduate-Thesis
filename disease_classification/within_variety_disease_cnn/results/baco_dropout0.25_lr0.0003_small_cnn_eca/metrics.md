# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.593 [0.585, 0.605] | 0.729 [0.720, 0.748] | 0.489 [0.482, 0.504] | 0.520 [0.513, 0.530] | 0.607 [0.599, 0.620] |
| CNN + ECA, mean pool | 0.577 [0.548, 0.605] | 0.561 [0.514, 0.607] | 0.589 [0.553, 0.624] | 0.508 [0.479, 0.538] | 0.533 [0.500, 0.569] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 78 | 29 | 72 | 69 |
| CNN + ECA, mean pool | 60 | 47 | 58 | 83 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.528 [0.484, 0.577] | 0.563 [0.504, 0.630] | 0.487 [0.416, 0.558] | 0.567 [0.525, 0.610] | 0.565 [0.517, 0.614] |
| CNN + ECA, mean pool | 0.468 [0.419, 0.520] | 0.259 [0.193, 0.326] | 0.717 [0.646, 0.788] | 0.522 [0.426, 0.613] | 0.347 [0.268, 0.423] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 76 | 59 | 58 | 55 |
| CNN + ECA, mean pool | 35 | 100 | 32 | 81 |
