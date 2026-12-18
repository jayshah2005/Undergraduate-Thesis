# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.465 ± 0.035 | 0.357 ± 0.241 | 0.546 ± 0.148 | 0.344 ± 0.095 | 0.338 ± 0.158 |
| CNN, mean pool | 0.450 ± 0.027 | 0.284 ± 0.068 | 0.576 ± 0.058 | 0.334 ± 0.044 | 0.306 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 38.2 | 68.8 | 64.0 | 77.0 |
| CNN, mean pool | 30.4 | 76.6 | 59.8 | 81.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.514 ± 0.023 | 0.407 ± 0.119 | 0.641 ± 0.121 | 0.577 ± 0.025 | 0.469 ± 0.083 |
| CNN, mean pool | 0.515 ± 0.021 | 0.424 ± 0.060 | 0.623 ± 0.063 | 0.574 ± 0.027 | 0.485 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55.0 | 80.0 | 40.6 | 72.4 |
| CNN, mean pool | 57.2 | 77.8 | 42.6 | 70.4 |
