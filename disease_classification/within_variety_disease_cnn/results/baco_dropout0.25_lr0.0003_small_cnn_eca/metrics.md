# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.524 ± 0.066 | 0.598 ± 0.116 | 0.468 ± 0.163 | 0.467 ± 0.051 | 0.518 ± 0.051 |
| CNN + ECA, mean pool | 0.552 ± 0.054 | 0.557 ± 0.118 | 0.548 ± 0.127 | 0.487 ± 0.046 | 0.514 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 64.0 | 43.0 | 75.0 | 66.0 |
| CNN + ECA, mean pool | 59.6 | 47.4 | 63.8 | 77.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.503 ± 0.037 | 0.533 ± 0.221 | 0.467 ± 0.203 | 0.542 ± 0.025 | 0.517 ± 0.142 |
| CNN + ECA, mean pool | 0.490 ± 0.018 | 0.391 ± 0.127 | 0.607 ± 0.116 | 0.542 ± 0.011 | 0.445 ± 0.091 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 72.0 | 63.0 | 60.2 | 52.8 |
| CNN + ECA, mean pool | 52.8 | 82.2 | 44.4 | 68.6 |
