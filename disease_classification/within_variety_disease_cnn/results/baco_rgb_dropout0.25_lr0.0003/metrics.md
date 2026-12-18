# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.435 ± 0.035 | 0.321 ± 0.142 | 0.522 ± 0.105 | 0.327 ± 0.066 | 0.319 ± 0.101 |
| CNN, mean pool | 0.437 ± 0.031 | 0.191 ± 0.126 | 0.624 ± 0.122 | 0.257 ± 0.077 | 0.213 ± 0.108 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 34.4 | 72.6 | 67.4 | 73.6 |
| CNN, mean pool | 20.4 | 86.6 | 53.0 | 88.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.509 ± 0.019 | 0.415 ± 0.082 | 0.621 ± 0.082 | 0.567 ± 0.024 | 0.476 ± 0.052 |
| CNN, mean pool | 0.514 ± 0.008 | 0.419 ± 0.096 | 0.627 ± 0.106 | 0.575 ± 0.016 | 0.479 ± 0.056 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 56.0 | 79.0 | 42.8 | 70.2 |
| CNN, mean pool | 56.6 | 78.4 | 42.2 | 70.8 |
