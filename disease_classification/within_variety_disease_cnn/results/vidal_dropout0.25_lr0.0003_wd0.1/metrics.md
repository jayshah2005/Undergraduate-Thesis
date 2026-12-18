# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.508 ± 0.153 | 0.400 ± 0.160 | 0.521 ± 0.182 | 0.092 ± 0.035 | 0.146 ± 0.050 |
| CNN, mean pool | 0.430 ± 0.124 | 0.469 ± 0.142 | 0.426 ± 0.153 | 0.086 ± 0.008 | 0.144 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10.4 | 15.6 | 107.4 | 116.6 |
| CNN, mean pool | 12.2 | 13.8 | 128.6 | 95.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.461 ± 0.024 | 0.403 ± 0.068 | 0.590 ± 0.088 | 0.690 ± 0.017 | 0.506 ± 0.055 |
| CNN, mean pool | 0.466 ± 0.024 | 0.434 ± 0.046 | 0.540 ± 0.052 | 0.679 ± 0.019 | 0.528 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 69.8 | 103.2 | 31.6 | 45.4 |
| CNN, mean pool | 75.0 | 98.0 | 35.4 | 41.6 |
