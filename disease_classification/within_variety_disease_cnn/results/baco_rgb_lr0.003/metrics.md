# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.519 ± 0.040 | 0.471 ± 0.140 | 0.556 ± 0.147 | 0.447 ± 0.034 | 0.450 ± 0.075 |
| CNN, mean pool | 0.519 ± 0.044 | 0.550 ± 0.285 | 0.496 ± 0.230 | 0.418 ± 0.100 | 0.453 ± 0.212 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 50.4 | 56.6 | 62.6 | 78.4 |
| CNN, mean pool | 58.8 | 48.2 | 71.0 | 70.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.507 ± 0.020 | 0.361 ± 0.077 | 0.681 ± 0.106 | 0.581 ± 0.037 | 0.440 ± 0.052 |
| CNN, mean pool | 0.509 ± 0.021 | 0.458 ± 0.100 | 0.570 ± 0.081 | 0.559 ± 0.014 | 0.499 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 48.8 | 86.2 | 36.0 | 77.0 |
| CNN, mean pool | 61.8 | 73.2 | 48.6 | 64.4 |
