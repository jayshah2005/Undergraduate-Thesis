# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.458 ± 0.107 | 0.431 ± 0.137 | 0.461 ± 0.135 | 0.084 ± 0.006 | 0.140 ± 0.014 |
| CNN + ECA, mean pool | 0.481 ± 0.142 | 0.377 ± 0.173 | 0.493 ± 0.177 | 0.077 ± 0.016 | 0.126 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 11.2 | 14.8 | 120.8 | 103.2 |
| CNN + ECA, mean pool | 9.8 | 16.2 | 113.6 | 110.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.509 ± 0.037 | 0.512 ± 0.067 | 0.501 ± 0.034 | 0.696 ± 0.014 | 0.589 ± 0.048 |
| CNN + ECA, mean pool | 0.524 ± 0.046 | 0.514 ± 0.109 | 0.545 ± 0.114 | 0.720 ± 0.024 | 0.594 ± 0.075 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 88.6 | 84.4 | 38.4 | 38.6 |
| CNN + ECA, mean pool | 89.0 | 84.0 | 35.0 | 42.0 |
