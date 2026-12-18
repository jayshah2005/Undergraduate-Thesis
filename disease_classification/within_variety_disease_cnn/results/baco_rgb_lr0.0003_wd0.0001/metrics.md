# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.464 ± 0.036 | 0.357 ± 0.241 | 0.545 ± 0.149 | 0.343 ± 0.096 | 0.338 ± 0.158 |
| CNN, mean pool | 0.451 ± 0.028 | 0.284 ± 0.068 | 0.577 ± 0.059 | 0.335 ± 0.045 | 0.306 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 38.2 | 68.8 | 64.2 | 76.8 |
| CNN, mean pool | 30.4 | 76.6 | 59.6 | 81.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.510 ± 0.022 | 0.410 ± 0.123 | 0.628 ± 0.122 | 0.570 ± 0.022 | 0.468 ± 0.086 |
| CNN, mean pool | 0.515 ± 0.025 | 0.419 ± 0.046 | 0.628 ± 0.046 | 0.574 ± 0.030 | 0.484 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55.4 | 79.6 | 42.0 | 71.0 |
| CNN, mean pool | 56.6 | 78.4 | 42.0 | 71.0 |
