# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.556 ± 0.038 | 0.514 ± 0.103 | 0.589 ± 0.124 | 0.491 ± 0.039 | 0.497 ± 0.043 |
| CNN, mean pool | 0.539 ± 0.046 | 0.531 ± 0.060 | 0.545 ± 0.080 | 0.471 ± 0.042 | 0.498 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55.0 | 52.0 | 58.0 | 83.0 |
| CNN, mean pool | 56.8 | 50.2 | 64.2 | 76.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.494 ± 0.043 | 0.430 ± 0.140 | 0.572 ± 0.137 | 0.546 ± 0.052 | 0.470 ± 0.103 |
| CNN, mean pool | 0.481 ± 0.023 | 0.406 ± 0.060 | 0.570 ± 0.113 | 0.536 ± 0.043 | 0.458 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 58.0 | 77.0 | 48.4 | 64.6 |
| CNN, mean pool | 54.8 | 80.2 | 48.6 | 64.4 |
