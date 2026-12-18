# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.525 ± 0.058 | 0.572 ± 0.120 | 0.489 ± 0.124 | 0.461 ± 0.049 | 0.507 ± 0.063 |
| CNN + ECA, mean pool | 0.550 ± 0.058 | 0.507 ± 0.157 | 0.583 ± 0.186 | 0.492 ± 0.052 | 0.484 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 61.2 | 45.8 | 72.0 | 69.0 |
| CNN + ECA, mean pool | 54.2 | 52.8 | 58.8 | 82.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.518 ± 0.032 | 0.588 ± 0.209 | 0.434 ± 0.210 | 0.554 ± 0.021 | 0.552 ± 0.130 |
| CNN + ECA, mean pool | 0.495 ± 0.013 | 0.407 ± 0.102 | 0.600 ± 0.102 | 0.549 ± 0.013 | 0.462 ± 0.065 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 79.4 | 55.6 | 64.0 | 49.0 |
| CNN + ECA, mean pool | 55.0 | 80.0 | 45.2 | 67.8 |
