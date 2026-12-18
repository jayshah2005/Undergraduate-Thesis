# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.535 ± 0.047 | 0.501 ± 0.081 | 0.562 ± 0.123 | 0.470 ± 0.044 | 0.481 ± 0.036 |
| CNN + ECA, mean pool | 0.581 ± 0.010 | 0.540 ± 0.073 | 0.611 ± 0.047 | 0.513 ± 0.011 | 0.525 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 53.6 | 53.4 | 61.8 | 79.2 |
| CNN + ECA, mean pool | 57.8 | 49.2 | 54.8 | 86.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.515 ± 0.025 | 0.514 ± 0.109 | 0.517 ± 0.116 | 0.561 ± 0.023 | 0.531 ± 0.059 |
| CNN + ECA, mean pool | 0.512 ± 0.018 | 0.458 ± 0.110 | 0.577 ± 0.154 | 0.572 ± 0.043 | 0.500 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 69.4 | 65.6 | 54.6 | 58.4 |
| CNN + ECA, mean pool | 61.8 | 73.2 | 47.8 | 65.2 |
