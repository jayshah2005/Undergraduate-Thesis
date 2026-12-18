# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.521 ± 0.065 | 0.555 ± 0.121 | 0.495 ± 0.154 | 0.460 ± 0.056 | 0.497 ± 0.063 |
| CNN, mean pool | 0.482 ± 0.096 | 0.540 ± 0.114 | 0.438 ± 0.190 | 0.431 ± 0.084 | 0.473 ± 0.075 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 59.4 | 47.6 | 71.2 | 69.8 |
| CNN, mean pool | 57.8 | 49.2 | 79.2 | 61.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.499 ± 0.018 | 0.372 ± 0.132 | 0.651 ± 0.131 | 0.562 ± 0.023 | 0.436 ± 0.096 |
| CNN, mean pool | 0.496 ± 0.029 | 0.388 ± 0.132 | 0.625 ± 0.113 | 0.551 ± 0.032 | 0.447 ± 0.086 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 50.2 | 84.8 | 39.4 | 73.6 |
| CNN, mean pool | 52.4 | 82.6 | 42.4 | 70.6 |
