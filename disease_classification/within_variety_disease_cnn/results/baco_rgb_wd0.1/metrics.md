# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.486 ± 0.060 | 0.368 ± 0.234 | 0.576 ± 0.092 | 0.364 ± 0.114 | 0.358 ± 0.174 |
| CNN, mean pool | 0.481 ± 0.055 | 0.471 ± 0.109 | 0.488 ± 0.028 | 0.407 ± 0.061 | 0.436 ± 0.082 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 39.4 | 67.6 | 59.8 | 81.2 |
| CNN, mean pool | 50.4 | 56.6 | 72.2 | 68.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.514 ± 0.027 | 0.419 ± 0.172 | 0.627 ± 0.165 | 0.575 ± 0.029 | 0.470 ± 0.104 |
| CNN, mean pool | 0.523 ± 0.024 | 0.443 ± 0.115 | 0.618 ± 0.091 | 0.579 ± 0.017 | 0.496 ± 0.079 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 56.6 | 78.4 | 42.2 | 70.8 |
| CNN, mean pool | 59.8 | 75.2 | 43.2 | 69.8 |
