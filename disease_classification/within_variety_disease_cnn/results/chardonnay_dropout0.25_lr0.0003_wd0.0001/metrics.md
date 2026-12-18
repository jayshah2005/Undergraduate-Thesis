# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.510 ± 0.033 | 0.570 ± 0.099 | 0.453 ± 0.082 | 0.497 ± 0.033 | 0.529 ± 0.060 |
| CNN, mean pool | 0.524 ± 0.013 | 0.543 ± 0.072 | 0.506 ± 0.065 | 0.512 ± 0.012 | 0.525 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 69.6 | 52.4 | 70.0 | 58.0 |
| CNN, mean pool | 66.2 | 55.8 | 63.2 | 64.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.560 ± 0.069 | 0.470 ± 0.072 | 0.609 ± 0.141 | 0.411 ± 0.075 | 0.430 ± 0.021 |
| CNN, mean pool | 0.585 ± 0.071 | 0.407 ± 0.058 | 0.681 ± 0.132 | 0.423 ± 0.061 | 0.409 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41.4 | 46.6 | 63.4 | 98.6 |
| CNN, mean pool | 35.8 | 52.2 | 51.6 | 110.4 |
