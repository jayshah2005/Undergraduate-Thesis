# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.338 ± 0.047 | 0.592 ± 0.084 | 0.308 ± 0.059 | 0.090 ± 0.009 | 0.156 ± 0.016 |
| CNN + ECA, mean pool | 0.458 ± 0.112 | 0.369 ± 0.206 | 0.468 ± 0.148 | 0.070 ± 0.018 | 0.117 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 15.4 | 10.6 | 155.0 | 69.0 |
| CNN + ECA, mean pool | 9.6 | 16.4 | 119.2 | 104.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.488 ± 0.038 | 0.451 ± 0.092 | 0.571 ± 0.111 | 0.705 ± 0.026 | 0.545 ± 0.074 |
| CNN + ECA, mean pool | 0.526 ± 0.066 | 0.502 ± 0.101 | 0.579 ± 0.037 | 0.725 ± 0.033 | 0.590 ± 0.078 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 78.0 | 95.0 | 33.0 | 44.0 |
| CNN + ECA, mean pool | 86.8 | 86.2 | 32.4 | 44.6 |
