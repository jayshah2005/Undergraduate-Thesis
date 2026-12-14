# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.593 [0.585, 0.605] | 0.729 [0.720, 0.748] | 0.489 [0.482, 0.504] | 0.520 [0.513, 0.530] | 0.607 [0.599, 0.620] |
| CNN + ECA, mean pool | 0.569 [0.556, 0.581] | 0.477 [0.467, 0.495] | 0.638 [0.624, 0.645] | 0.500 [0.485, 0.514] | 0.488 [0.476, 0.505] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 78 | 29 | 72 | 69 |
| CNN + ECA, mean pool | 51 | 56 | 51 | 90 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.540 [0.492, 0.589] | 0.637 [0.570, 0.704] | 0.425 [0.354, 0.496] | 0.570 [0.530, 0.608] | 0.601 [0.555, 0.645] |
| CNN + ECA, mean pool | 0.480 [0.431, 0.532] | 0.289 [0.222, 0.356] | 0.708 [0.637, 0.779] | 0.542 [0.453, 0.627] | 0.377 [0.301, 0.450] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 86 | 49 | 65 | 48 |
| CNN + ECA, mean pool | 39 | 96 | 33 | 80 |
