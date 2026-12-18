# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.495 ± 0.145 | 0.408 ± 0.129 | 0.505 ± 0.170 | 0.092 ± 0.032 | 0.147 ± 0.045 |
| CNN, mean pool | 0.462 ± 0.112 | 0.438 ± 0.111 | 0.464 ± 0.136 | 0.087 ± 0.011 | 0.145 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10.6 | 15.4 | 110.8 | 113.2 |
| CNN, mean pool | 11.4 | 14.6 | 120.0 | 104.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.468 ± 0.025 | 0.412 ± 0.075 | 0.595 ± 0.096 | 0.697 ± 0.017 | 0.514 ± 0.059 |
| CNN, mean pool | 0.467 ± 0.018 | 0.439 ± 0.038 | 0.530 ± 0.038 | 0.677 ± 0.011 | 0.532 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 71.2 | 101.8 | 31.2 | 45.8 |
| CNN, mean pool | 76.0 | 97.0 | 36.2 | 40.8 |
