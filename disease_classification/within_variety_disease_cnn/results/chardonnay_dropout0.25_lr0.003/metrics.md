# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.541 ± 0.050 | 0.564 ± 0.134 | 0.519 ± 0.137 | 0.530 ± 0.043 | 0.540 ± 0.074 |
| CNN, mean pool | 0.560 ± 0.020 | 0.577 ± 0.043 | 0.544 ± 0.078 | 0.549 ± 0.024 | 0.561 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 68.8 | 53.2 | 61.6 | 66.4 |
| CNN, mean pool | 70.4 | 51.6 | 58.4 | 69.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.578 ± 0.042 | 0.461 ± 0.085 | 0.641 ± 0.073 | 0.413 ± 0.052 | 0.433 ± 0.055 |
| CNN, mean pool | 0.618 ± 0.093 | 0.470 ± 0.068 | 0.698 ± 0.173 | 0.485 ± 0.093 | 0.467 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40.6 | 47.4 | 58.2 | 103.8 |
| CNN, mean pool | 41.4 | 46.6 | 49.0 | 113.0 |
