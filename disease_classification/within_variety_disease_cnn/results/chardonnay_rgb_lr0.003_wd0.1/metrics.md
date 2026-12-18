# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.557 ± 0.018 | 0.436 ± 0.084 | 0.672 ± 0.078 | 0.560 ± 0.023 | 0.486 ± 0.052 |
| CNN, mean pool | 0.561 ± 0.021 | 0.574 ± 0.088 | 0.548 ± 0.095 | 0.550 ± 0.026 | 0.558 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 53.2 | 68.8 | 42.0 | 86.0 |
| CNN, mean pool | 70.0 | 52.0 | 57.8 | 70.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.632 ± 0.032 | 0.461 ± 0.103 | 0.725 ± 0.075 | 0.480 ± 0.050 | 0.465 ± 0.059 |
| CNN, mean pool | 0.630 ± 0.033 | 0.523 ± 0.075 | 0.689 ± 0.033 | 0.476 ± 0.044 | 0.498 ± 0.056 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40.6 | 47.4 | 44.6 | 117.4 |
| CNN, mean pool | 46.0 | 42.0 | 50.4 | 111.6 |
