# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.544 [0.504, 0.584] | 0.269 [0.192, 0.385] | 0.576 [0.531, 0.621] | 0.069 [0.049, 0.093] | 0.109 [0.078, 0.148] |
| CNN + ECA, mean pool | 0.524 [0.476, 0.572] | 0.308 [0.231, 0.385] | 0.549 [0.500, 0.598] | 0.073 [0.053, 0.096] | 0.119 [0.086, 0.155] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 7 | 19 | 95 | 129 |
| CNN + ECA, mean pool | 8 | 18 | 101 | 123 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.480 [0.448, 0.516] | 0.457 [0.416, 0.497] | 0.532 [0.468, 0.597] | 0.687 [0.652, 0.721] | 0.549 [0.512, 0.584] |
| CNN + ECA, mean pool | 0.524 [0.480, 0.568] | 0.514 [0.457, 0.572] | 0.545 [0.481, 0.610] | 0.718 [0.680, 0.756] | 0.599 [0.550, 0.643] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 79 | 94 | 36 | 41 |
| CNN + ECA, mean pool | 89 | 84 | 35 | 42 |
