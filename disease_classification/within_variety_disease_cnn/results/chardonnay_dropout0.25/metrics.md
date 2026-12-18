# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.544 ± 0.026 | 0.470 ± 0.153 | 0.614 ± 0.121 | 0.535 ± 0.031 | 0.490 ± 0.107 |
| CNN, mean pool | 0.555 ± 0.029 | 0.490 ± 0.116 | 0.617 ± 0.135 | 0.556 ± 0.037 | 0.513 ± 0.060 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 57.4 | 64.6 | 49.4 | 78.6 |
| CNN, mean pool | 59.8 | 62.2 | 49.0 | 79.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.594 ± 0.064 | 0.418 ± 0.109 | 0.690 ± 0.127 | 0.429 ± 0.063 | 0.416 ± 0.077 |
| CNN, mean pool | 0.594 ± 0.049 | 0.436 ± 0.065 | 0.679 ± 0.097 | 0.432 ± 0.052 | 0.430 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 36.8 | 51.2 | 50.2 | 111.8 |
| CNN, mean pool | 38.4 | 49.6 | 52.0 | 110.0 |
