# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.518 ± 0.061 | 0.598 ± 0.123 | 0.457 ± 0.160 | 0.460 ± 0.049 | 0.514 ± 0.051 |
| CNN + ECA, mean pool | 0.568 ± 0.023 | 0.602 ± 0.117 | 0.542 ± 0.074 | 0.498 ± 0.024 | 0.542 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 64.0 | 43.0 | 76.6 | 64.4 |
| CNN + ECA, mean pool | 64.4 | 42.6 | 64.6 | 76.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.495 ± 0.015 | 0.455 ± 0.111 | 0.543 ± 0.127 | 0.545 ± 0.023 | 0.489 ± 0.068 |
| CNN + ECA, mean pool | 0.506 ± 0.036 | 0.421 ± 0.080 | 0.609 ± 0.023 | 0.558 ± 0.041 | 0.478 ± 0.068 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 61.4 | 73.6 | 51.6 | 61.4 |
| CNN + ECA, mean pool | 56.8 | 78.2 | 44.2 | 68.8 |
