# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.585 [0.556, 0.613] | 0.579 [0.533, 0.626] | 0.589 [0.560, 0.617] | 0.517 [0.488, 0.545] | 0.546 [0.514, 0.580] |
| CNN + ECA, mean pool | 0.577 [0.569, 0.589] | 0.486 [0.467, 0.514] | 0.645 [0.645, 0.645] | 0.510 [0.500, 0.524] | 0.498 [0.483, 0.519] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 62 | 45 | 58 | 83 |
| CNN + ECA, mean pool | 52 | 55 | 50 | 91 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.500 [0.460, 0.540] | 0.585 [0.526, 0.644] | 0.398 [0.345, 0.451] | 0.537 [0.504, 0.571] | 0.560 [0.518, 0.604] |
| CNN + ECA, mean pool | 0.520 [0.480, 0.565] | 0.526 [0.467, 0.585] | 0.513 [0.460, 0.575] | 0.563 [0.524, 0.608] | 0.544 [0.494, 0.593] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 79 | 56 | 68 | 45 |
| CNN + ECA, mean pool | 71 | 64 | 55 | 58 |
