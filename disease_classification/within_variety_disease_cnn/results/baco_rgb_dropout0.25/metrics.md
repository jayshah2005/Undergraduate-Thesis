# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.498 ± 0.088 | 0.441 ± 0.151 | 0.540 ± 0.149 | 0.424 ± 0.082 | 0.425 ± 0.102 |
| CNN, mean pool | 0.460 ± 0.058 | 0.273 ± 0.068 | 0.603 ± 0.139 | 0.348 ± 0.046 | 0.301 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 47.2 | 59.8 | 64.8 | 76.2 |
| CNN, mean pool | 29.2 | 77.8 | 56.0 | 85.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.502 ± 0.023 | 0.468 ± 0.088 | 0.543 ± 0.100 | 0.552 ± 0.030 | 0.503 ± 0.052 |
| CNN, mean pool | 0.523 ± 0.024 | 0.434 ± 0.174 | 0.628 ± 0.182 | 0.591 ± 0.035 | 0.482 ± 0.108 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 63.2 | 71.8 | 51.6 | 61.4 |
| CNN, mean pool | 58.6 | 76.4 | 42.0 | 71.0 |
