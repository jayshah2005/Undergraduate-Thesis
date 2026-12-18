# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.522 ± 0.024 | 0.544 ± 0.142 | 0.500 ± 0.114 | 0.506 ± 0.023 | 0.518 ± 0.087 |
| CNN, mean pool | 0.526 ± 0.015 | 0.556 ± 0.066 | 0.498 ± 0.076 | 0.514 ± 0.016 | 0.533 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 66.4 | 55.6 | 64.0 | 64.0 |
| CNN, mean pool | 67.8 | 54.2 | 64.2 | 63.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.576 ± 0.061 | 0.459 ± 0.075 | 0.640 ± 0.129 | 0.424 ± 0.074 | 0.432 ± 0.024 |
| CNN, mean pool | 0.576 ± 0.070 | 0.434 ± 0.056 | 0.653 ± 0.131 | 0.418 ± 0.064 | 0.420 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40.4 | 47.6 | 58.4 | 103.6 |
| CNN, mean pool | 38.2 | 49.8 | 56.2 | 105.8 |
