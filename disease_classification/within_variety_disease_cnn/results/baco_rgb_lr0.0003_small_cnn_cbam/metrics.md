# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.482 ± 0.050 | 0.544 ± 0.192 | 0.435 ± 0.157 | 0.415 ± 0.050 | 0.462 ± 0.115 |
| CNN + CBAM, mean pool | 0.499 ± 0.085 | 0.467 ± 0.299 | 0.523 ± 0.273 | 0.410 ± 0.133 | 0.408 ± 0.191 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 58.2 | 48.8 | 79.6 | 61.4 |
| CNN + CBAM, mean pool | 50.0 | 57.0 | 67.2 | 73.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.498 ± 0.021 | 0.396 ± 0.065 | 0.621 ± 0.047 | 0.554 ± 0.024 | 0.460 ± 0.051 |
| CNN + CBAM, mean pool | 0.509 ± 0.021 | 0.449 ± 0.163 | 0.581 ± 0.165 | 0.562 ± 0.022 | 0.488 ± 0.087 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 53.4 | 81.6 | 42.8 | 70.2 |
| CNN + CBAM, mean pool | 60.6 | 74.4 | 47.4 | 65.6 |
