# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.545 ± 0.018 | 0.387 ± 0.050 | 0.695 ± 0.035 | 0.547 ± 0.026 | 0.452 ± 0.039 |
| CNN, mean pool | 0.550 ± 0.021 | 0.467 ± 0.039 | 0.630 ± 0.033 | 0.546 ± 0.026 | 0.503 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 47.2 | 74.8 | 39.0 | 89.0 |
| CNN, mean pool | 57.0 | 65.0 | 47.4 | 80.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.630 ± 0.014 | 0.466 ± 0.085 | 0.720 ± 0.067 | 0.477 ± 0.019 | 0.467 ± 0.038 |
| CNN, mean pool | 0.622 ± 0.032 | 0.530 ± 0.055 | 0.673 ± 0.043 | 0.469 ± 0.039 | 0.496 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41.0 | 47.0 | 45.4 | 116.6 |
| CNN, mean pool | 46.6 | 41.4 | 53.0 | 109.0 |
