# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.502 ± 0.076 | 0.555 ± 0.188 | 0.461 ± 0.155 | 0.436 ± 0.070 | 0.480 ± 0.111 |
| CNN + CBAM, mean pool | 0.492 ± 0.079 | 0.542 ± 0.141 | 0.454 ± 0.130 | 0.429 ± 0.077 | 0.475 ± 0.095 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 59.4 | 47.6 | 76.0 | 65.0 |
| CNN + CBAM, mean pool | 58.0 | 49.0 | 77.0 | 64.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.506 ± 0.020 | 0.439 ± 0.117 | 0.588 ± 0.112 | 0.559 ± 0.020 | 0.485 ± 0.073 |
| CNN + CBAM, mean pool | 0.507 ± 0.024 | 0.381 ± 0.126 | 0.658 ± 0.179 | 0.584 ± 0.050 | 0.448 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 59.2 | 75.8 | 46.6 | 66.4 |
| CNN + CBAM, mean pool | 51.4 | 83.6 | 38.6 | 74.4 |
