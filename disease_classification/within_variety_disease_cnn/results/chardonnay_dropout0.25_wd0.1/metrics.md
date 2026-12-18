# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.568 ± 0.023 | 0.523 ± 0.057 | 0.611 ± 0.061 | 0.563 ± 0.030 | 0.541 ± 0.033 |
| CNN, mean pool | 0.538 ± 0.039 | 0.533 ± 0.088 | 0.542 ± 0.109 | 0.528 ± 0.041 | 0.527 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 63.8 | 58.2 | 49.8 | 78.2 |
| CNN, mean pool | 65.0 | 57.0 | 58.6 | 69.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.584 ± 0.054 | 0.405 ± 0.099 | 0.681 ± 0.095 | 0.412 ± 0.066 | 0.403 ± 0.074 |
| CNN, mean pool | 0.538 ± 0.043 | 0.507 ± 0.112 | 0.556 ± 0.119 | 0.385 ± 0.023 | 0.432 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 35.6 | 52.4 | 51.6 | 110.4 |
| CNN, mean pool | 44.6 | 43.4 | 72.0 | 90.0 |
