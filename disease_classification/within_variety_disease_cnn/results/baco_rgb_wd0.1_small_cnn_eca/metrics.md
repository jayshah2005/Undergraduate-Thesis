# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.497 ± 0.058 | 0.329 ± 0.194 | 0.624 ± 0.077 | 0.376 ± 0.111 | 0.344 ± 0.151 |
| CNN + ECA, mean pool | 0.471 ± 0.053 | 0.342 ± 0.216 | 0.569 ± 0.237 | 0.375 ± 0.042 | 0.331 ± 0.127 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 35.2 | 71.8 | 53.0 | 88.0 |
| CNN + ECA, mean pool | 36.6 | 70.4 | 60.8 | 80.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.498 ± 0.015 | 0.410 ± 0.076 | 0.604 ± 0.101 | 0.555 ± 0.022 | 0.468 ± 0.044 |
| CNN + ECA, mean pool | 0.494 ± 0.017 | 0.354 ± 0.047 | 0.660 ± 0.051 | 0.555 ± 0.022 | 0.431 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 55.4 | 79.6 | 44.8 | 68.2 |
| CNN + ECA, mean pool | 47.8 | 87.2 | 38.4 | 74.6 |
