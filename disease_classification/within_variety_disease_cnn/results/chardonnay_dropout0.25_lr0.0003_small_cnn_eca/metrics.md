# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.528 ± 0.032 | 0.585 ± 0.040 | 0.473 ± 0.070 | 0.516 ± 0.031 | 0.547 ± 0.026 |
| CNN + ECA, mean pool | 0.534 ± 0.018 | 0.593 ± 0.067 | 0.477 ± 0.097 | 0.522 ± 0.021 | 0.553 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 71.4 | 50.6 | 67.4 | 60.6 |
| CNN + ECA, mean pool | 72.4 | 49.6 | 67.0 | 61.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.568 ± 0.021 | 0.384 ± 0.094 | 0.668 ± 0.080 | 0.386 ± 0.016 | 0.381 ± 0.048 |
| CNN + ECA, mean pool | 0.526 ± 0.018 | 0.461 ± 0.044 | 0.562 ± 0.035 | 0.364 ± 0.018 | 0.406 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 33.8 | 54.2 | 53.8 | 108.2 |
| CNN + ECA, mean pool | 40.6 | 47.4 | 71.0 | 91.0 |
