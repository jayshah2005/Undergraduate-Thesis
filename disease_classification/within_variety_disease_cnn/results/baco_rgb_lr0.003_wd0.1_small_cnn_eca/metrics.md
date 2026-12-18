# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.498 ± 0.049 | 0.413 ± 0.171 | 0.562 ± 0.091 | 0.408 ± 0.062 | 0.404 ± 0.109 |
| CNN + ECA, mean pool | 0.525 ± 0.019 | 0.421 ± 0.207 | 0.604 ± 0.150 | 0.436 ± 0.047 | 0.413 ± 0.124 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 44.2 | 62.8 | 61.8 | 79.2 |
| CNN + ECA, mean pool | 45.0 | 62.0 | 55.8 | 85.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.505 ± 0.024 | 0.378 ± 0.076 | 0.657 ± 0.069 | 0.568 ± 0.032 | 0.451 ± 0.054 |
| CNN + ECA, mean pool | 0.513 ± 0.031 | 0.357 ± 0.085 | 0.699 ± 0.061 | 0.585 ± 0.037 | 0.439 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 51.0 | 84.0 | 38.8 | 74.2 |
| CNN + ECA, mean pool | 48.2 | 86.8 | 34.0 | 79.0 |
