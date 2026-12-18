# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.431 ± 0.105 | 0.377 ± 0.162 | 0.438 ± 0.133 | 0.070 ± 0.018 | 0.117 ± 0.033 |
| CNN, mean pool | 0.485 ± 0.141 | 0.438 ± 0.148 | 0.490 ± 0.172 | 0.094 ± 0.023 | 0.151 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9.8 | 16.2 | 126.0 | 98.0 |
| CNN, mean pool | 11.4 | 14.6 | 114.2 | 109.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.486 ± 0.050 | 0.467 ± 0.114 | 0.530 ± 0.100 | 0.689 ± 0.020 | 0.551 ± 0.086 |
| CNN, mean pool | 0.472 ± 0.055 | 0.455 ± 0.107 | 0.509 ± 0.070 | 0.673 ± 0.025 | 0.539 ± 0.079 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 80.8 | 92.2 | 36.2 | 40.8 |
| CNN, mean pool | 78.8 | 94.2 | 37.8 | 39.2 |
