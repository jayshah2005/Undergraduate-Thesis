# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.513 ± 0.066 | 0.536 ± 0.141 | 0.495 ± 0.109 | 0.445 ± 0.060 | 0.482 ± 0.090 |
| CNN, mean pool | 0.508 ± 0.074 | 0.479 ± 0.147 | 0.530 ± 0.075 | 0.431 ± 0.084 | 0.451 ± 0.109 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 57.4 | 49.6 | 71.2 | 69.8 |
| CNN, mean pool | 51.2 | 55.8 | 66.2 | 74.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.496 ± 0.010 | 0.490 ± 0.064 | 0.503 ± 0.070 | 0.541 ± 0.011 | 0.513 ± 0.033 |
| CNN, mean pool | 0.497 ± 0.033 | 0.481 ± 0.175 | 0.515 ± 0.158 | 0.538 ± 0.033 | 0.496 ± 0.115 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 66.2 | 68.8 | 56.2 | 56.8 |
| CNN, mean pool | 65.0 | 70.0 | 54.8 | 58.2 |
