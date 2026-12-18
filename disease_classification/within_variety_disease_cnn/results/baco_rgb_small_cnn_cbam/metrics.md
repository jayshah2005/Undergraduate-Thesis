# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.471 ± 0.047 | 0.471 ± 0.132 | 0.471 ± 0.113 | 0.400 ± 0.049 | 0.428 ± 0.085 |
| CNN + CBAM, mean pool | 0.485 ± 0.075 | 0.394 ± 0.213 | 0.553 ± 0.241 | 0.415 ± 0.080 | 0.370 ± 0.148 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 50.4 | 56.6 | 74.6 | 66.4 |
| CNN + CBAM, mean pool | 42.2 | 64.8 | 63.0 | 78.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.496 ± 0.026 | 0.427 ± 0.051 | 0.579 ± 0.008 | 0.546 ± 0.028 | 0.479 ± 0.043 |
| CNN + CBAM, mean pool | 0.490 ± 0.031 | 0.384 ± 0.197 | 0.618 ± 0.182 | 0.532 ± 0.044 | 0.424 ± 0.169 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 57.6 | 77.4 | 47.6 | 65.4 |
| CNN + CBAM, mean pool | 51.8 | 83.2 | 43.2 | 69.8 |
