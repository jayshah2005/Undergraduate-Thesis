# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.586 ± 0.009 | 0.634 ± 0.101 | 0.550 ± 0.078 | 0.517 ± 0.009 | 0.566 ± 0.045 |
| CNN + CBAM, mean pool | 0.535 ± 0.059 | 0.619 ± 0.147 | 0.472 ± 0.169 | 0.475 ± 0.047 | 0.530 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 67.8 | 39.2 | 63.4 | 77.6 |
| CNN + CBAM, mean pool | 66.2 | 40.8 | 74.4 | 66.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.486 ± 0.018 | 0.338 ± 0.132 | 0.664 ± 0.163 | 0.555 ± 0.035 | 0.404 ± 0.106 |
| CNN + CBAM, mean pool | 0.490 ± 0.031 | 0.474 ± 0.156 | 0.510 ± 0.136 | 0.531 ± 0.035 | 0.492 ± 0.101 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 45.6 | 89.4 | 38.0 | 75.0 |
| CNN + CBAM, mean pool | 64.0 | 71.0 | 55.4 | 57.6 |
