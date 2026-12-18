# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.538 ± 0.032 | 0.582 ± 0.054 | 0.497 ± 0.105 | 0.528 ± 0.035 | 0.551 ± 0.017 |
| CNN, mean pool | 0.537 ± 0.034 | 0.574 ± 0.058 | 0.502 ± 0.102 | 0.526 ± 0.036 | 0.547 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 71.0 | 51.0 | 64.4 | 63.6 |
| CNN, mean pool | 70.0 | 52.0 | 63.8 | 64.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.557 ± 0.063 | 0.411 ± 0.078 | 0.636 ± 0.115 | 0.386 ± 0.055 | 0.394 ± 0.053 |
| CNN, mean pool | 0.561 ± 0.069 | 0.493 ± 0.105 | 0.598 ± 0.158 | 0.413 ± 0.058 | 0.440 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 36.2 | 51.8 | 59.0 | 103.0 |
| CNN, mean pool | 43.4 | 44.6 | 65.2 | 96.8 |
