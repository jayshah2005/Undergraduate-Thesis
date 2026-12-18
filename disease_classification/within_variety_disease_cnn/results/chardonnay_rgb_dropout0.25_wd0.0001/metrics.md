# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.539 ± 0.011 | 0.449 ± 0.140 | 0.625 ± 0.117 | 0.533 ± 0.008 | 0.477 ± 0.092 |
| CNN, mean pool | 0.550 ± 0.031 | 0.495 ± 0.045 | 0.603 ± 0.062 | 0.544 ± 0.034 | 0.518 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 54.8 | 67.2 | 48.0 | 80.0 |
| CNN, mean pool | 60.4 | 61.6 | 50.8 | 77.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.617 ± 0.018 | 0.473 ± 0.138 | 0.695 ± 0.093 | 0.458 ± 0.018 | 0.455 ± 0.085 |
| CNN, mean pool | 0.614 ± 0.031 | 0.448 ± 0.043 | 0.704 ± 0.038 | 0.452 ± 0.044 | 0.449 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41.6 | 46.4 | 49.4 | 112.6 |
| CNN, mean pool | 39.4 | 48.6 | 48.0 | 114.0 |
