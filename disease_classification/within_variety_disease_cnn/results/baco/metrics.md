# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.512 ± 0.058 | 0.598 ± 0.143 | 0.447 ± 0.186 | 0.457 ± 0.048 | 0.510 ± 0.047 |
| CNN, mean pool | 0.513 ± 0.049 | 0.598 ± 0.130 | 0.448 ± 0.139 | 0.454 ± 0.040 | 0.511 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 64.0 | 43.0 | 78.0 | 63.0 |
| CNN, mean pool | 64.0 | 43.0 | 77.8 | 63.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.494 ± 0.018 | 0.404 ± 0.086 | 0.600 ± 0.100 | 0.549 ± 0.026 | 0.461 ± 0.058 |
| CNN, mean pool | 0.477 ± 0.018 | 0.361 ± 0.067 | 0.614 ± 0.068 | 0.527 ± 0.027 | 0.426 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 54.6 | 80.4 | 45.2 | 67.8 |
| CNN, mean pool | 48.8 | 86.2 | 43.6 | 69.4 |
