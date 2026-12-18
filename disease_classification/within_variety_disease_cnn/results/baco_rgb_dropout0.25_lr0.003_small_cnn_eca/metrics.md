# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.481 ± 0.070 | 0.316 ± 0.149 | 0.607 ± 0.146 | 0.371 ± 0.084 | 0.333 ± 0.117 |
| CNN + ECA, mean pool | 0.536 ± 0.044 | 0.404 ± 0.093 | 0.637 ± 0.142 | 0.473 ± 0.066 | 0.425 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 33.8 | 73.2 | 55.4 | 85.6 |
| CNN + ECA, mean pool | 43.2 | 63.8 | 51.2 | 89.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.499 ± 0.010 | 0.372 ± 0.066 | 0.651 ± 0.093 | 0.565 ± 0.029 | 0.444 ± 0.042 |
| CNN + ECA, mean pool | 0.498 ± 0.016 | 0.313 ± 0.055 | 0.720 ± 0.070 | 0.576 ± 0.039 | 0.402 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 50.2 | 84.8 | 39.4 | 73.6 |
| CNN + ECA, mean pool | 42.2 | 92.8 | 31.6 | 81.4 |
