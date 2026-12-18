# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.487 ± 0.058 | 0.447 ± 0.205 | 0.518 ± 0.122 | 0.400 ± 0.075 | 0.413 ± 0.132 |
| CNN + ECA, mean pool | 0.518 ± 0.038 | 0.357 ± 0.086 | 0.640 ± 0.091 | 0.430 ± 0.061 | 0.386 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 47.8 | 59.2 | 68.0 | 73.0 |
| CNN + ECA, mean pool | 38.2 | 68.8 | 50.8 | 90.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.494 ± 0.013 | 0.376 ± 0.065 | 0.634 ± 0.054 | 0.550 ± 0.011 | 0.445 ± 0.047 |
| CNN + ECA, mean pool | 0.498 ± 0.019 | 0.333 ± 0.067 | 0.694 ± 0.062 | 0.566 ± 0.032 | 0.416 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 50.8 | 84.2 | 41.4 | 71.6 |
| CNN + ECA, mean pool | 45.0 | 90.0 | 34.6 | 78.4 |
