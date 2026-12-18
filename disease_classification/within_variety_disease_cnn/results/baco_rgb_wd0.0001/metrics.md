# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.469 ± 0.062 | 0.486 ± 0.212 | 0.455 ± 0.127 | 0.390 ± 0.073 | 0.426 ± 0.132 |
| CNN, mean pool | 0.498 ± 0.062 | 0.436 ± 0.148 | 0.546 ± 0.092 | 0.413 ± 0.085 | 0.420 ± 0.117 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 52.0 | 55.0 | 76.8 | 64.2 |
| CNN, mean pool | 46.6 | 60.4 | 64.0 | 77.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.518 ± 0.025 | 0.413 ± 0.146 | 0.642 ± 0.129 | 0.580 ± 0.022 | 0.471 ± 0.099 |
| CNN, mean pool | 0.516 ± 0.019 | 0.477 ± 0.127 | 0.563 ± 0.118 | 0.566 ± 0.010 | 0.510 ± 0.078 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55.8 | 79.2 | 40.4 | 72.6 |
| CNN, mean pool | 64.4 | 70.6 | 49.4 | 63.6 |
