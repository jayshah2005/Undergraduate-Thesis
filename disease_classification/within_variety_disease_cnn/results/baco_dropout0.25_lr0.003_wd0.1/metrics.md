# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.569 ± 0.036 | 0.593 ± 0.113 | 0.552 ± 0.097 | 0.502 ± 0.035 | 0.539 ± 0.058 |
| CNN, mean pool | 0.537 ± 0.041 | 0.533 ± 0.114 | 0.540 ± 0.139 | 0.472 ± 0.033 | 0.494 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 63.4 | 43.6 | 63.2 | 77.8 |
| CNN, mean pool | 57.0 | 50.0 | 64.8 | 76.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.486 ± 0.021 | 0.415 ± 0.114 | 0.572 ± 0.135 | 0.539 ± 0.025 | 0.460 ± 0.079 |
| CNN, mean pool | 0.499 ± 0.014 | 0.441 ± 0.113 | 0.568 ± 0.157 | 0.555 ± 0.024 | 0.484 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 56.0 | 79.0 | 48.4 | 64.6 |
| CNN, mean pool | 59.6 | 75.4 | 48.8 | 64.2 |
