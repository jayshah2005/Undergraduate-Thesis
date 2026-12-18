# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.539 ± 0.024 | 0.590 ± 0.091 | 0.491 ± 0.094 | 0.525 ± 0.022 | 0.553 ± 0.046 |
| CNN, mean pool | 0.536 ± 0.039 | 0.546 ± 0.082 | 0.527 ± 0.137 | 0.529 ± 0.041 | 0.533 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 72.0 | 50.0 | 65.2 | 62.8 |
| CNN, mean pool | 66.6 | 55.4 | 60.6 | 67.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.564 ± 0.077 | 0.530 ± 0.049 | 0.583 ± 0.137 | 0.418 ± 0.061 | 0.463 ± 0.035 |
| CNN, mean pool | 0.590 ± 0.053 | 0.464 ± 0.020 | 0.659 ± 0.073 | 0.430 ± 0.063 | 0.445 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 46.6 | 41.4 | 67.6 | 94.4 |
| CNN, mean pool | 40.8 | 47.2 | 55.2 | 106.8 |
