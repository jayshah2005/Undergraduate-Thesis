# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.514 ± 0.070 | 0.488 ± 0.121 | 0.533 ± 0.089 | 0.440 ± 0.076 | 0.461 ± 0.093 |
| CNN, mean pool | 0.507 ± 0.073 | 0.495 ± 0.153 | 0.516 ± 0.073 | 0.431 ± 0.082 | 0.459 ± 0.109 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 52.2 | 54.8 | 65.8 | 75.2 |
| CNN, mean pool | 53.0 | 54.0 | 68.2 | 72.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.519 ± 0.019 | 0.542 ± 0.077 | 0.492 ± 0.054 | 0.560 ± 0.012 | 0.549 ± 0.044 |
| CNN, mean pool | 0.502 ± 0.017 | 0.493 ± 0.131 | 0.513 ± 0.134 | 0.548 ± 0.013 | 0.512 ± 0.075 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 73.2 | 61.8 | 57.4 | 55.6 |
| CNN, mean pool | 66.6 | 68.4 | 55.0 | 58.0 |
