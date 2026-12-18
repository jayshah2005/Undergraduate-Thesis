# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.511 ± 0.020 | 0.533 ± 0.142 | 0.491 ± 0.116 | 0.496 ± 0.023 | 0.507 ± 0.085 |
| CNN, mean pool | 0.554 ± 0.022 | 0.562 ± 0.067 | 0.545 ± 0.046 | 0.541 ± 0.019 | 0.550 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 65.0 | 57.0 | 65.2 | 62.8 |
| CNN, mean pool | 68.6 | 53.4 | 58.2 | 69.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.546 ± 0.071 | 0.411 ± 0.106 | 0.619 ± 0.164 | 0.384 ± 0.055 | 0.386 ± 0.029 |
| CNN, mean pool | 0.602 ± 0.055 | 0.414 ± 0.090 | 0.705 ± 0.101 | 0.438 ± 0.076 | 0.421 ± 0.066 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 36.2 | 51.8 | 61.8 | 100.2 |
| CNN, mean pool | 36.4 | 51.6 | 47.8 | 114.2 |
