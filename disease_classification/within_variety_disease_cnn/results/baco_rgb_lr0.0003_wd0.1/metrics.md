# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.462 ± 0.043 | 0.357 ± 0.241 | 0.542 ± 0.153 | 0.342 ± 0.098 | 0.337 ± 0.159 |
| CNN, mean pool | 0.449 ± 0.028 | 0.282 ± 0.067 | 0.576 ± 0.058 | 0.333 ± 0.045 | 0.304 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 38.2 | 68.8 | 64.6 | 76.4 |
| CNN, mean pool | 30.2 | 76.8 | 59.8 | 81.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.519 ± 0.021 | 0.425 ± 0.095 | 0.630 ± 0.114 | 0.582 ± 0.034 | 0.486 ± 0.060 |
| CNN, mean pool | 0.510 ± 0.021 | 0.415 ± 0.057 | 0.625 ± 0.045 | 0.569 ± 0.023 | 0.478 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 57.4 | 77.6 | 41.8 | 71.2 |
| CNN, mean pool | 56.0 | 79.0 | 42.4 | 70.6 |
