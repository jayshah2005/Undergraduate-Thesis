# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.559 ± 0.033 | 0.566 ± 0.119 | 0.553 ± 0.106 | 0.547 ± 0.037 | 0.551 ± 0.067 |
| CNN + ECA, mean pool | 0.546 ± 0.009 | 0.582 ± 0.093 | 0.511 ± 0.098 | 0.533 ± 0.013 | 0.553 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 69.0 | 53.0 | 57.2 | 70.8 |
| CNN + ECA, mean pool | 71.0 | 51.0 | 62.6 | 65.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.552 ± 0.078 | 0.493 ± 0.086 | 0.584 ± 0.148 | 0.404 ± 0.067 | 0.437 ± 0.041 |
| CNN + ECA, mean pool | 0.552 ± 0.076 | 0.518 ± 0.085 | 0.570 ± 0.160 | 0.408 ± 0.057 | 0.449 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 43.4 | 44.6 | 67.4 | 94.6 |
| CNN + ECA, mean pool | 45.6 | 42.4 | 69.6 | 92.4 |
