# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.530 ± 0.026 | 0.402 ± 0.101 | 0.652 ± 0.098 | 0.524 ± 0.033 | 0.449 ± 0.070 |
| CNN + CBAM, mean pool | 0.538 ± 0.025 | 0.382 ± 0.106 | 0.688 ± 0.136 | 0.546 ± 0.040 | 0.441 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 49.0 | 73.0 | 44.6 | 83.4 |
| CNN + CBAM, mean pool | 46.6 | 75.4 | 40.0 | 88.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.598 ± 0.028 | 0.507 ± 0.050 | 0.647 ± 0.047 | 0.439 ± 0.030 | 0.470 ± 0.032 |
| CNN + CBAM, mean pool | 0.609 ± 0.033 | 0.416 ± 0.116 | 0.714 ± 0.088 | 0.445 ± 0.041 | 0.422 ± 0.065 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 44.6 | 43.4 | 57.2 | 104.8 |
| CNN + CBAM, mean pool | 36.6 | 51.4 | 46.4 | 115.6 |
