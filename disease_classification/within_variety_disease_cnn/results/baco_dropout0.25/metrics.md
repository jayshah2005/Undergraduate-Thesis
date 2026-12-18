# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.539 ± 0.055 | 0.544 ± 0.083 | 0.535 ± 0.102 | 0.473 ± 0.047 | 0.503 ± 0.051 |
| CNN, mean pool | 0.507 ± 0.075 | 0.579 ± 0.025 | 0.452 ± 0.117 | 0.451 ± 0.064 | 0.506 ± 0.049 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 58.2 | 48.8 | 65.6 | 75.4 |
| CNN, mean pool | 62.0 | 45.0 | 77.2 | 63.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.506 ± 0.026 | 0.514 ± 0.163 | 0.496 ± 0.199 | 0.559 ± 0.054 | 0.520 ± 0.086 |
| CNN, mean pool | 0.506 ± 0.024 | 0.464 ± 0.100 | 0.558 ± 0.138 | 0.561 ± 0.033 | 0.501 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 69.4 | 65.6 | 57.0 | 56.0 |
| CNN, mean pool | 62.6 | 72.4 | 50.0 | 63.0 |
