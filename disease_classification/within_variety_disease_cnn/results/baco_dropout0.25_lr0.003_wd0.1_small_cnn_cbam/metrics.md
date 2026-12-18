# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.585 ± 0.007 | 0.684 ± 0.056 | 0.511 ± 0.034 | 0.515 ± 0.005 | 0.587 ± 0.023 |
| CNN + CBAM, mean pool | 0.523 ± 0.058 | 0.527 ± 0.139 | 0.519 ± 0.185 | 0.462 ± 0.043 | 0.481 ± 0.063 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 73.2 | 33.8 | 69.0 | 72.0 |
| CNN + CBAM, mean pool | 56.4 | 50.6 | 67.8 | 73.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.506 ± 0.035 | 0.446 ± 0.172 | 0.577 ± 0.167 | 0.560 ± 0.030 | 0.480 ± 0.117 |
| CNN + CBAM, mean pool | 0.509 ± 0.038 | 0.499 ± 0.160 | 0.520 ± 0.125 | 0.548 ± 0.034 | 0.513 ± 0.118 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 60.2 | 74.8 | 47.8 | 65.2 |
| CNN + CBAM, mean pool | 67.4 | 67.6 | 54.2 | 58.8 |
