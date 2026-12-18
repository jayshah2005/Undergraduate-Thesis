# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.533 ± 0.011 | 0.518 ± 0.100 | 0.547 ± 0.085 | 0.521 ± 0.010 | 0.516 ± 0.051 |
| CNN, mean pool | 0.532 ± 0.034 | 0.577 ± 0.052 | 0.489 ± 0.092 | 0.521 ± 0.031 | 0.546 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 63.2 | 58.8 | 58.0 | 70.0 |
| CNN, mean pool | 70.4 | 51.6 | 65.4 | 62.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.586 ± 0.088 | 0.484 ± 0.053 | 0.641 ± 0.136 | 0.436 ± 0.083 | 0.455 ± 0.057 |
| CNN, mean pool | 0.640 ± 0.015 | 0.425 ± 0.073 | 0.757 ± 0.037 | 0.486 ± 0.026 | 0.451 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 42.6 | 45.4 | 58.2 | 103.8 |
| CNN, mean pool | 37.4 | 50.6 | 39.4 | 122.6 |
