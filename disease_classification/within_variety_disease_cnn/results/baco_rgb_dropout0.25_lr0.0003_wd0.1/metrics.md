# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.438 ± 0.035 | 0.323 ± 0.143 | 0.525 ± 0.102 | 0.330 ± 0.066 | 0.322 ± 0.102 |
| CNN, mean pool | 0.433 ± 0.024 | 0.194 ± 0.108 | 0.614 ± 0.099 | 0.264 ± 0.063 | 0.219 ± 0.089 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 34.6 | 72.4 | 67.0 | 74.0 |
| CNN, mean pool | 20.8 | 86.2 | 54.4 | 86.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.510 ± 0.020 | 0.424 ± 0.088 | 0.612 ± 0.079 | 0.566 ± 0.022 | 0.481 ± 0.057 |
| CNN, mean pool | 0.512 ± 0.008 | 0.416 ± 0.077 | 0.627 ± 0.098 | 0.574 ± 0.019 | 0.478 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 57.2 | 77.8 | 43.8 | 69.2 |
| CNN, mean pool | 56.2 | 78.8 | 42.2 | 70.8 |
