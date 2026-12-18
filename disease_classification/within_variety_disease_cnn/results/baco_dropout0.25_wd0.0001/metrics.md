# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.554 ± 0.052 | 0.563 ± 0.143 | 0.548 ± 0.169 | 0.491 ± 0.037 | 0.516 ± 0.056 |
| CNN, mean pool | 0.480 ± 0.057 | 0.540 ± 0.062 | 0.434 ± 0.117 | 0.424 ± 0.051 | 0.473 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 60.2 | 46.8 | 63.8 | 77.2 |
| CNN, mean pool | 57.8 | 49.2 | 79.8 | 61.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.508 ± 0.030 | 0.498 ± 0.099 | 0.520 ± 0.136 | 0.558 ± 0.041 | 0.521 ± 0.049 |
| CNN, mean pool | 0.511 ± 0.023 | 0.453 ± 0.093 | 0.581 ± 0.136 | 0.573 ± 0.056 | 0.498 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 67.2 | 67.8 | 54.2 | 58.8 |
| CNN, mean pool | 61.2 | 73.8 | 47.4 | 65.6 |
