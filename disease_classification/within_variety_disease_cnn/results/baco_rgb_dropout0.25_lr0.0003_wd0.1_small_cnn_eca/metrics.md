# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.481 ± 0.037 | 0.262 ± 0.155 | 0.648 ± 0.133 | 0.334 ± 0.082 | 0.283 ± 0.140 |
| CNN + ECA, mean pool | 0.459 ± 0.044 | 0.402 ± 0.157 | 0.502 ± 0.178 | 0.379 ± 0.033 | 0.378 ± 0.088 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 28.0 | 79.0 | 49.6 | 91.4 |
| CNN + ECA, mean pool | 43.0 | 64.0 | 70.2 | 70.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.491 ± 0.034 | 0.381 ± 0.129 | 0.623 ± 0.084 | 0.542 ± 0.027 | 0.441 ± 0.088 |
| CNN + ECA, mean pool | 0.502 ± 0.014 | 0.372 ± 0.090 | 0.658 ± 0.089 | 0.566 ± 0.016 | 0.444 ± 0.064 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 51.4 | 83.6 | 42.6 | 70.4 |
| CNN + ECA, mean pool | 50.2 | 84.8 | 38.6 | 74.4 |
