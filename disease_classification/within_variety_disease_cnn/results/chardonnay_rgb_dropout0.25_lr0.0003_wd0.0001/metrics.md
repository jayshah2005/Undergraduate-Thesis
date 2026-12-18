# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.546 ± 0.030 | 0.390 ± 0.047 | 0.694 ± 0.061 | 0.551 ± 0.045 | 0.455 ± 0.038 |
| CNN, mean pool | 0.550 ± 0.031 | 0.464 ± 0.104 | 0.633 ± 0.137 | 0.557 ± 0.051 | 0.496 ± 0.060 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 47.6 | 74.4 | 39.2 | 88.8 |
| CNN, mean pool | 56.6 | 65.4 | 47.0 | 81.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.591 ± 0.035 | 0.457 ± 0.116 | 0.664 ± 0.099 | 0.429 ± 0.038 | 0.435 ± 0.059 |
| CNN, mean pool | 0.595 ± 0.026 | 0.439 ± 0.109 | 0.680 ± 0.034 | 0.422 ± 0.054 | 0.428 ± 0.080 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40.2 | 47.8 | 54.4 | 107.6 |
| CNN, mean pool | 38.6 | 49.4 | 51.8 | 110.2 |
