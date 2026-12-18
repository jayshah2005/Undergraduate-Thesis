# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.554 ± 0.018 | 0.556 ± 0.041 | 0.553 ± 0.067 | 0.544 ± 0.023 | 0.549 ± 0.015 |
| CNN, mean pool | 0.550 ± 0.018 | 0.602 ± 0.034 | 0.500 ± 0.063 | 0.535 ± 0.019 | 0.566 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 67.8 | 54.2 | 57.2 | 70.8 |
| CNN, mean pool | 73.4 | 48.6 | 64.0 | 64.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.601 ± 0.050 | 0.491 ± 0.123 | 0.660 ± 0.121 | 0.445 ± 0.050 | 0.460 ± 0.057 |
| CNN, mean pool | 0.642 ± 0.042 | 0.436 ± 0.044 | 0.754 ± 0.084 | 0.502 ± 0.065 | 0.462 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43.2 | 44.8 | 55.0 | 107.0 |
| CNN, mean pool | 38.4 | 49.6 | 39.8 | 122.2 |
