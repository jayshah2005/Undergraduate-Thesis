# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.565 [0.528, 0.601] | 0.598 [0.542, 0.654] | 0.539 [0.489, 0.589] | 0.496 [0.463, 0.531] | 0.542 [0.504, 0.581] |
| CNN + ECA, mean pool | 0.573 [0.569, 0.581] | 0.477 [0.467, 0.495] | 0.645 [0.645, 0.645] | 0.505 [0.500, 0.515] | 0.490 [0.483, 0.505] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 64 | 43 | 65 | 76 |
| CNN + ECA, mean pool | 51 | 56 | 50 | 91 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.484 [0.435, 0.532] | 0.504 [0.437, 0.578] | 0.460 [0.398, 0.522] | 0.527 [0.481, 0.573] | 0.515 [0.459, 0.570] |
| CNN + ECA, mean pool | 0.524 [0.480, 0.573] | 0.548 [0.481, 0.622] | 0.496 [0.434, 0.558] | 0.565 [0.521, 0.610] | 0.556 [0.506, 0.609] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 68 | 67 | 61 | 52 |
| CNN + ECA, mean pool | 74 | 61 | 57 | 56 |
