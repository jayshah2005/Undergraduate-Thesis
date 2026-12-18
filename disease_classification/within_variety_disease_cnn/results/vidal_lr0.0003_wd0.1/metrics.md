# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.431 ± 0.130 | 0.385 ± 0.165 | 0.437 ± 0.162 | 0.072 ± 0.016 | 0.119 ± 0.030 |
| CNN, mean pool | 0.435 ± 0.181 | 0.477 ± 0.123 | 0.430 ± 0.215 | 0.097 ± 0.031 | 0.155 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10.0 | 16.0 | 126.2 | 97.8 |
| CNN, mean pool | 12.4 | 13.6 | 127.6 | 96.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.494 ± 0.054 | 0.475 ± 0.106 | 0.535 ± 0.065 | 0.694 ± 0.020 | 0.560 ± 0.082 |
| CNN, mean pool | 0.478 ± 0.044 | 0.465 ± 0.092 | 0.509 ± 0.080 | 0.679 ± 0.021 | 0.548 ± 0.064 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 82.2 | 90.8 | 35.8 | 41.2 |
| CNN, mean pool | 80.4 | 92.6 | 37.8 | 39.2 |
