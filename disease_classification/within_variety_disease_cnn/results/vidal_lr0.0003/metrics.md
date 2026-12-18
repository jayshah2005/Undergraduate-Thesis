# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.437 ± 0.098 | 0.354 ± 0.147 | 0.446 ± 0.124 | 0.067 ± 0.016 | 0.112 ± 0.030 |
| CNN, mean pool | 0.452 ± 0.090 | 0.469 ± 0.107 | 0.450 ± 0.110 | 0.091 ± 0.014 | 0.151 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9.2 | 16.8 | 124.0 | 100.0 |
| CNN, mean pool | 12.2 | 13.8 | 123.2 | 100.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.500 ± 0.058 | 0.489 ± 0.111 | 0.525 ± 0.073 | 0.695 ± 0.026 | 0.570 ± 0.083 |
| CNN, mean pool | 0.466 ± 0.041 | 0.434 ± 0.075 | 0.540 ± 0.069 | 0.678 ± 0.030 | 0.527 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 84.6 | 88.4 | 36.6 | 40.4 |
| CNN, mean pool | 75.0 | 98.0 | 35.4 | 41.6 |
