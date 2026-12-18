# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.554 ± 0.045 | 0.579 ± 0.088 | 0.535 ± 0.125 | 0.490 ± 0.036 | 0.527 ± 0.037 |
| CNN + ECA, mean pool | 0.553 ± 0.057 | 0.514 ± 0.083 | 0.583 ± 0.110 | 0.488 ± 0.053 | 0.497 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 62.0 | 45.0 | 65.6 | 75.4 |
| CNN + ECA, mean pool | 55.0 | 52.0 | 58.8 | 82.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.514 ± 0.021 | 0.501 ± 0.060 | 0.529 ± 0.070 | 0.560 ± 0.024 | 0.527 ± 0.034 |
| CNN + ECA, mean pool | 0.503 ± 0.017 | 0.465 ± 0.096 | 0.549 ± 0.111 | 0.555 ± 0.024 | 0.500 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 67.6 | 67.4 | 53.2 | 59.8 |
| CNN + ECA, mean pool | 62.8 | 72.2 | 51.0 | 62.0 |
