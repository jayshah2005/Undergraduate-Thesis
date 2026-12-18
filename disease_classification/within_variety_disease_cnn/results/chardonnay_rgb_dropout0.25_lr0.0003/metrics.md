# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.550 ± 0.028 | 0.393 ± 0.042 | 0.700 ± 0.049 | 0.557 ± 0.042 | 0.460 ± 0.036 |
| CNN, mean pool | 0.552 ± 0.025 | 0.475 ± 0.100 | 0.625 ± 0.122 | 0.554 ± 0.039 | 0.504 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 48.0 | 74.0 | 38.4 | 89.6 |
| CNN, mean pool | 58.0 | 64.0 | 48.0 | 80.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.590 ± 0.043 | 0.486 ± 0.079 | 0.646 ± 0.079 | 0.431 ± 0.051 | 0.454 ± 0.045 |
| CNN, mean pool | 0.580 ± 0.030 | 0.443 ± 0.085 | 0.654 ± 0.050 | 0.409 ± 0.044 | 0.424 ± 0.060 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 42.8 | 45.2 | 57.4 | 104.6 |
| CNN, mean pool | 39.0 | 49.0 | 56.0 | 106.0 |
