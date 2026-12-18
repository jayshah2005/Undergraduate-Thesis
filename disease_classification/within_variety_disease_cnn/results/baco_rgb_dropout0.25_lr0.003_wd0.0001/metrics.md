# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.523 ± 0.080 | 0.499 ± 0.089 | 0.540 ± 0.096 | 0.454 ± 0.077 | 0.474 ± 0.078 |
| CNN, mean pool | 0.472 ± 0.085 | 0.497 ± 0.089 | 0.452 ± 0.178 | 0.416 ± 0.070 | 0.448 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 53.4 | 53.6 | 64.8 | 76.2 |
| CNN, mean pool | 53.2 | 53.8 | 77.2 | 63.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.514 ± 0.021 | 0.382 ± 0.111 | 0.671 ± 0.120 | 0.587 ± 0.036 | 0.454 ± 0.076 |
| CNN, mean pool | 0.512 ± 0.026 | 0.419 ± 0.164 | 0.623 ± 0.143 | 0.570 ± 0.015 | 0.471 ± 0.095 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 51.6 | 83.4 | 37.2 | 75.8 |
| CNN, mean pool | 56.6 | 78.4 | 42.6 | 70.4 |
