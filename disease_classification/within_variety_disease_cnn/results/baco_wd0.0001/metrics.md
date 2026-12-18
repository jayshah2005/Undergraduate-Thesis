# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.504 ± 0.047 | 0.596 ± 0.146 | 0.434 ± 0.178 | 0.450 ± 0.037 | 0.504 ± 0.046 |
| CNN, mean pool | 0.511 ± 0.061 | 0.602 ± 0.119 | 0.443 ± 0.085 | 0.449 ± 0.052 | 0.513 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 63.8 | 43.2 | 79.8 | 61.2 |
| CNN, mean pool | 64.4 | 42.6 | 78.6 | 62.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.492 ± 0.013 | 0.410 ± 0.097 | 0.589 ± 0.107 | 0.546 ± 0.019 | 0.463 ± 0.061 |
| CNN, mean pool | 0.487 ± 0.034 | 0.376 ± 0.092 | 0.619 ± 0.102 | 0.543 ± 0.051 | 0.440 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55.4 | 79.6 | 46.4 | 66.6 |
| CNN, mean pool | 50.8 | 84.2 | 43.0 | 70.0 |
