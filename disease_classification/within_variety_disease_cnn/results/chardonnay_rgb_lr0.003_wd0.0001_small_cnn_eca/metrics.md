# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.545 ± 0.025 | 0.554 ± 0.079 | 0.536 ± 0.110 | 0.536 ± 0.031 | 0.541 ± 0.028 |
| CNN + ECA, mean pool | 0.542 ± 0.020 | 0.431 ± 0.102 | 0.647 ± 0.124 | 0.543 ± 0.030 | 0.474 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 67.6 | 54.4 | 59.4 | 68.6 |
| CNN + ECA, mean pool | 52.6 | 69.4 | 45.2 | 82.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.617 ± 0.023 | 0.502 ± 0.085 | 0.679 ± 0.073 | 0.462 ± 0.023 | 0.477 ± 0.037 |
| CNN + ECA, mean pool | 0.630 ± 0.031 | 0.430 ± 0.061 | 0.738 ± 0.059 | 0.474 ± 0.045 | 0.448 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 44.2 | 43.8 | 52.0 | 110.0 |
| CNN + ECA, mean pool | 37.8 | 50.2 | 42.4 | 119.6 |
