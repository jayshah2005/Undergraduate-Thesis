# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.521 ± 0.045 | 0.604 ± 0.044 | 0.458 ± 0.107 | 0.462 ± 0.037 | 0.521 ± 0.016 |
| CNN, mean pool | 0.516 ± 0.039 | 0.514 ± 0.098 | 0.518 ± 0.113 | 0.451 ± 0.040 | 0.475 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 64.6 | 42.4 | 76.4 | 64.6 |
| CNN, mean pool | 55.0 | 52.0 | 68.0 | 73.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.505 ± 0.031 | 0.476 ± 0.066 | 0.540 ± 0.071 | 0.553 ± 0.033 | 0.510 ± 0.045 |
| CNN, mean pool | 0.513 ± 0.014 | 0.473 ± 0.134 | 0.561 ± 0.162 | 0.568 ± 0.026 | 0.505 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 64.2 | 70.8 | 52.0 | 61.0 |
| CNN, mean pool | 63.8 | 71.2 | 49.6 | 63.4 |
