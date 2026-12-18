# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.531 ± 0.054 | 0.561 ± 0.111 | 0.509 ± 0.162 | 0.472 ± 0.047 | 0.506 ± 0.037 |
| CNN, mean pool | 0.532 ± 0.041 | 0.583 ± 0.124 | 0.494 ± 0.156 | 0.472 ± 0.030 | 0.514 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 60.0 | 47.0 | 69.2 | 71.8 |
| CNN, mean pool | 62.4 | 44.6 | 71.4 | 69.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.505 ± 0.021 | 0.412 ± 0.070 | 0.616 ± 0.060 | 0.561 ± 0.025 | 0.473 ± 0.050 |
| CNN, mean pool | 0.512 ± 0.023 | 0.439 ± 0.107 | 0.600 ± 0.121 | 0.570 ± 0.027 | 0.489 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55.6 | 79.4 | 43.4 | 69.6 |
| CNN, mean pool | 59.2 | 75.8 | 45.2 | 67.8 |
