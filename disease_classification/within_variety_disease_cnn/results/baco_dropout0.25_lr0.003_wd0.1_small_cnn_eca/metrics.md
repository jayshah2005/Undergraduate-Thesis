# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.581 ± 0.009 | 0.527 ± 0.107 | 0.621 ± 0.074 | 0.513 ± 0.010 | 0.516 ± 0.058 |
| CNN + ECA, mean pool | 0.573 ± 0.018 | 0.587 ± 0.172 | 0.562 ± 0.134 | 0.504 ± 0.019 | 0.533 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 56.4 | 50.6 | 53.4 | 87.6 |
| CNN + ECA, mean pool | 62.8 | 44.2 | 61.8 | 79.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.505 ± 0.019 | 0.511 ± 0.075 | 0.497 ± 0.066 | 0.548 ± 0.015 | 0.527 ± 0.042 |
| CNN + ECA, mean pool | 0.521 ± 0.025 | 0.449 ± 0.070 | 0.607 ± 0.107 | 0.582 ± 0.041 | 0.503 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 69.0 | 66.0 | 56.8 | 56.2 |
| CNN + ECA, mean pool | 60.6 | 74.4 | 44.4 | 68.6 |
