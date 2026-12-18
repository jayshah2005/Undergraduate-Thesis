# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.473 ± 0.079 | 0.426 ± 0.112 | 0.508 ± 0.072 | 0.395 ± 0.082 | 0.409 ± 0.094 |
| CNN + ECA, mean pool | 0.486 ± 0.038 | 0.445 ± 0.146 | 0.518 ± 0.166 | 0.414 ± 0.024 | 0.418 ± 0.071 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 45.6 | 61.4 | 69.4 | 71.6 |
| CNN + ECA, mean pool | 47.6 | 59.4 | 68.0 | 73.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.505 ± 0.023 | 0.382 ± 0.095 | 0.651 ± 0.085 | 0.567 ± 0.029 | 0.452 ± 0.064 |
| CNN + ECA, mean pool | 0.506 ± 0.026 | 0.431 ± 0.092 | 0.595 ± 0.066 | 0.558 ± 0.024 | 0.483 ± 0.065 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 51.6 | 83.4 | 39.4 | 73.6 |
| CNN + ECA, mean pool | 58.2 | 76.8 | 45.8 | 67.2 |
