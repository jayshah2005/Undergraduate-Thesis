# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.548 ± 0.048 | 0.518 ± 0.158 | 0.572 ± 0.192 | 0.487 ± 0.035 | 0.490 ± 0.059 |
| CNN, mean pool | 0.531 ± 0.043 | 0.538 ± 0.120 | 0.525 ± 0.152 | 0.468 ± 0.035 | 0.493 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55.4 | 51.6 | 60.4 | 80.6 |
| CNN, mean pool | 57.6 | 49.4 | 67.0 | 74.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.498 ± 0.008 | 0.456 ± 0.114 | 0.549 ± 0.124 | 0.549 ± 0.011 | 0.491 ± 0.068 |
| CNN, mean pool | 0.488 ± 0.033 | 0.385 ± 0.041 | 0.611 ± 0.043 | 0.541 ± 0.045 | 0.450 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 61.6 | 73.4 | 51.0 | 62.0 |
| CNN, mean pool | 52.0 | 83.0 | 44.0 | 69.0 |
