# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.533 ± 0.022 | 0.567 ± 0.135 | 0.500 ± 0.132 | 0.520 ± 0.019 | 0.535 ± 0.075 |
| CNN, mean pool | 0.545 ± 0.035 | 0.556 ± 0.044 | 0.534 ± 0.089 | 0.535 ± 0.036 | 0.544 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 69.2 | 52.8 | 64.0 | 64.0 |
| CNN, mean pool | 67.8 | 54.2 | 59.6 | 68.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.552 ± 0.056 | 0.427 ± 0.063 | 0.620 ± 0.105 | 0.385 ± 0.045 | 0.401 ± 0.037 |
| CNN, mean pool | 0.570 ± 0.057 | 0.452 ± 0.109 | 0.635 ± 0.117 | 0.408 ± 0.065 | 0.423 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 37.6 | 50.4 | 61.6 | 100.4 |
| CNN, mean pool | 39.8 | 48.2 | 59.2 | 102.8 |
