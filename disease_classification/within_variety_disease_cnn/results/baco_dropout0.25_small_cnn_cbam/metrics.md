# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.573 ± 0.017 | 0.634 ± 0.075 | 0.526 ± 0.040 | 0.503 ± 0.017 | 0.560 ± 0.038 |
| CNN + CBAM, mean pool | 0.547 ± 0.051 | 0.630 ± 0.103 | 0.484 ± 0.135 | 0.485 ± 0.041 | 0.543 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 67.8 | 39.2 | 66.8 | 74.2 |
| CNN + CBAM, mean pool | 67.4 | 39.6 | 72.8 | 68.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.510 ± 0.041 | 0.519 ± 0.268 | 0.499 ± 0.234 | 0.546 ± 0.022 | 0.502 ± 0.174 |
| CNN + CBAM, mean pool | 0.481 ± 0.043 | 0.427 ± 0.226 | 0.545 ± 0.198 | 0.515 ± 0.064 | 0.445 ± 0.163 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 70.0 | 65.0 | 56.6 | 56.4 |
| CNN + CBAM, mean pool | 57.6 | 77.4 | 51.4 | 61.6 |
