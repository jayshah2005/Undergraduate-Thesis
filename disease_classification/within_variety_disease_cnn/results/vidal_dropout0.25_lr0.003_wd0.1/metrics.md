# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.470 ± 0.082 | 0.469 ± 0.050 | 0.470 ± 0.089 | 0.095 ± 0.020 | 0.158 ± 0.030 |
| CNN, mean pool | 0.426 ± 0.085 | 0.546 ± 0.017 | 0.412 ± 0.096 | 0.099 ± 0.015 | 0.167 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 12.2 | 13.8 | 118.8 | 105.2 |
| CNN, mean pool | 14.2 | 11.8 | 131.8 | 92.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.511 ± 0.030 | 0.510 ± 0.050 | 0.514 ± 0.052 | 0.702 ± 0.021 | 0.590 ± 0.038 |
| CNN, mean pool | 0.499 ± 0.040 | 0.458 ± 0.070 | 0.592 ± 0.062 | 0.715 ± 0.030 | 0.556 ± 0.059 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 88.2 | 84.8 | 37.4 | 39.6 |
| CNN, mean pool | 79.2 | 93.8 | 31.4 | 45.6 |
