# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.521 ± 0.031 | 0.490 ± 0.133 | 0.545 ± 0.103 | 0.446 ± 0.036 | 0.462 ± 0.081 |
| CNN, mean pool | 0.525 ± 0.052 | 0.585 ± 0.242 | 0.479 ± 0.246 | 0.469 ± 0.036 | 0.490 ± 0.140 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 52.4 | 54.6 | 64.2 | 76.8 |
| CNN, mean pool | 62.6 | 44.4 | 73.4 | 67.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.515 ± 0.022 | 0.373 ± 0.064 | 0.685 ± 0.095 | 0.592 ± 0.047 | 0.454 ± 0.044 |
| CNN, mean pool | 0.519 ± 0.029 | 0.517 ± 0.096 | 0.522 ± 0.078 | 0.563 ± 0.025 | 0.536 ± 0.059 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 50.4 | 84.6 | 35.6 | 77.4 |
| CNN, mean pool | 69.8 | 65.2 | 54.0 | 59.0 |
