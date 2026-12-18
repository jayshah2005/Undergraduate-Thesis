# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.512 ± 0.075 | 0.568 ± 0.148 | 0.470 ± 0.090 | 0.445 ± 0.068 | 0.497 ± 0.096 |
| CNN, mean pool | 0.506 ± 0.071 | 0.479 ± 0.138 | 0.528 ± 0.078 | 0.430 ± 0.081 | 0.451 ± 0.103 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 60.8 | 46.2 | 74.8 | 66.2 |
| CNN, mean pool | 51.2 | 55.8 | 66.6 | 74.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.501 ± 0.014 | 0.496 ± 0.069 | 0.506 ± 0.069 | 0.546 ± 0.013 | 0.518 ± 0.039 |
| CNN, mean pool | 0.510 ± 0.015 | 0.493 ± 0.163 | 0.531 ± 0.175 | 0.561 ± 0.023 | 0.511 ± 0.096 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 67.0 | 68.0 | 55.8 | 57.2 |
| CNN, mean pool | 66.6 | 68.4 | 53.0 | 60.0 |
