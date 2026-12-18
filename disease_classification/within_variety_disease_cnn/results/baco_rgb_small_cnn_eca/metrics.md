# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.497 ± 0.067 | 0.374 ± 0.254 | 0.590 ± 0.102 | 0.374 ± 0.130 | 0.363 ± 0.187 |
| CNN + ECA, mean pool | 0.463 ± 0.063 | 0.366 ± 0.202 | 0.536 ± 0.245 | 0.389 ± 0.071 | 0.346 ± 0.117 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 40.0 | 67.0 | 57.8 | 83.2 |
| CNN + ECA, mean pool | 39.2 | 67.8 | 65.4 | 75.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.502 ± 0.012 | 0.394 ± 0.093 | 0.632 ± 0.095 | 0.562 ± 0.013 | 0.458 ± 0.064 |
| CNN + ECA, mean pool | 0.496 ± 0.010 | 0.357 ± 0.058 | 0.662 ± 0.069 | 0.560 ± 0.021 | 0.433 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 53.2 | 81.8 | 41.6 | 71.4 |
| CNN + ECA, mean pool | 48.2 | 86.8 | 38.2 | 74.8 |
