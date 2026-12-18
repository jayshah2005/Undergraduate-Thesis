# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.525 ± 0.040 | 0.387 ± 0.127 | 0.656 ± 0.120 | 0.518 ± 0.070 | 0.435 ± 0.092 |
| CNN + CBAM, mean pool | 0.532 ± 0.017 | 0.413 ± 0.085 | 0.645 ± 0.105 | 0.531 ± 0.031 | 0.459 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 47.2 | 74.8 | 44.0 | 84.0 |
| CNN + CBAM, mean pool | 50.4 | 71.6 | 45.4 | 82.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.643 ± 0.030 | 0.416 ± 0.030 | 0.767 ± 0.032 | 0.493 ± 0.049 | 0.451 ± 0.037 |
| CNN + CBAM, mean pool | 0.605 ± 0.041 | 0.430 ± 0.135 | 0.700 ± 0.089 | 0.437 ± 0.069 | 0.427 ± 0.085 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 36.6 | 51.4 | 37.8 | 124.2 |
| CNN + CBAM, mean pool | 37.8 | 50.2 | 48.6 | 113.4 |
