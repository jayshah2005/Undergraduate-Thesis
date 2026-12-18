# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.475 ± 0.067 | 0.445 ± 0.208 | 0.498 ± 0.207 | 0.385 ± 0.082 | 0.398 ± 0.159 |
| CNN + CBAM, mean pool | 0.494 ± 0.065 | 0.535 ± 0.257 | 0.462 ± 0.237 | 0.427 ± 0.106 | 0.453 ± 0.144 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 47.6 | 59.4 | 70.8 | 70.2 |
| CNN + CBAM, mean pool | 57.2 | 49.8 | 75.8 | 65.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.502 ± 0.024 | 0.400 ± 0.082 | 0.625 ± 0.063 | 0.558 ± 0.027 | 0.463 ± 0.064 |
| CNN + CBAM, mean pool | 0.513 ± 0.024 | 0.458 ± 0.117 | 0.579 ± 0.100 | 0.564 ± 0.016 | 0.498 ± 0.083 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 54.0 | 81.0 | 42.4 | 70.6 |
| CNN + CBAM, mean pool | 61.8 | 73.2 | 47.6 | 65.4 |
