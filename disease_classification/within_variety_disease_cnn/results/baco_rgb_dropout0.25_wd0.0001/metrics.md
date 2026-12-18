# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.492 ± 0.072 | 0.469 ± 0.160 | 0.509 ± 0.122 | 0.418 ± 0.068 | 0.436 ± 0.100 |
| CNN, mean pool | 0.446 ± 0.053 | 0.297 ± 0.060 | 0.559 ± 0.126 | 0.343 ± 0.046 | 0.315 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 50.2 | 56.8 | 69.2 | 71.8 |
| CNN, mean pool | 31.8 | 75.2 | 62.2 | 78.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.498 ± 0.011 | 0.456 ± 0.104 | 0.549 ± 0.114 | 0.548 ± 0.015 | 0.493 ± 0.059 |
| CNN, mean pool | 0.519 ± 0.028 | 0.444 ± 0.184 | 0.609 ± 0.177 | 0.581 ± 0.027 | 0.485 ± 0.112 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 61.6 | 73.4 | 51.0 | 62.0 |
| CNN, mean pool | 60.0 | 75.0 | 44.2 | 68.8 |
