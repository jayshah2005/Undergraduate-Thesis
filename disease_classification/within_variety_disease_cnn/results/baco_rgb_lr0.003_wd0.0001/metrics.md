# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.508 ± 0.046 | 0.479 ± 0.165 | 0.530 ± 0.157 | 0.434 ± 0.040 | 0.446 ± 0.093 |
| CNN, mean pool | 0.525 ± 0.057 | 0.563 ± 0.218 | 0.496 ± 0.210 | 0.463 ± 0.041 | 0.485 ± 0.128 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 51.2 | 55.8 | 66.2 | 74.8 |
| CNN, mean pool | 60.2 | 46.8 | 71.0 | 70.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.499 ± 0.009 | 0.326 ± 0.061 | 0.706 ± 0.064 | 0.571 ± 0.016 | 0.412 ± 0.045 |
| CNN, mean pool | 0.506 ± 0.018 | 0.496 ± 0.141 | 0.519 ± 0.133 | 0.551 ± 0.008 | 0.513 ± 0.088 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 44.0 | 91.0 | 33.2 | 79.8 |
| CNN, mean pool | 67.0 | 68.0 | 54.4 | 58.6 |
