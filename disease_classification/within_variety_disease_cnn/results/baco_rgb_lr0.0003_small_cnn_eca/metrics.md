# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.494 ± 0.064 | 0.222 ± 0.177 | 0.701 ± 0.169 | 0.343 ± 0.108 | 0.244 ± 0.178 |
| CNN + ECA, mean pool | 0.448 ± 0.053 | 0.411 ± 0.160 | 0.475 ± 0.193 | 0.376 ± 0.042 | 0.379 ± 0.087 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 23.8 | 83.2 | 42.2 | 98.8 |
| CNN + ECA, mean pool | 44.0 | 63.0 | 74.0 | 67.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.486 ± 0.012 | 0.336 ± 0.086 | 0.665 ± 0.111 | 0.550 ± 0.029 | 0.411 ± 0.059 |
| CNN + ECA, mean pool | 0.503 ± 0.012 | 0.364 ± 0.092 | 0.669 ± 0.097 | 0.570 ± 0.016 | 0.438 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 45.4 | 89.6 | 37.8 | 75.2 |
| CNN + ECA, mean pool | 49.2 | 85.8 | 37.4 | 75.6 |
