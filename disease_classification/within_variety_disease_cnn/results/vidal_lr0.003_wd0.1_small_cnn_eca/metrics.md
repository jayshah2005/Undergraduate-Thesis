# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.518 ± 0.144 | 0.369 ± 0.173 | 0.536 ± 0.180 | 0.083 ± 0.011 | 0.132 ± 0.026 |
| CNN + ECA, mean pool | 0.430 ± 0.089 | 0.500 ± 0.082 | 0.421 ± 0.108 | 0.092 ± 0.006 | 0.154 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 9.6 | 16.4 | 104.0 | 120.0 |
| CNN + ECA, mean pool | 13.0 | 13.0 | 129.6 | 94.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.509 ± 0.035 | 0.498 ± 0.084 | 0.532 ± 0.110 | 0.708 ± 0.027 | 0.581 ± 0.060 |
| CNN + ECA, mean pool | 0.511 ± 0.063 | 0.491 ± 0.116 | 0.556 ± 0.070 | 0.710 ± 0.028 | 0.576 ± 0.086 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 86.2 | 86.8 | 36.0 | 41.0 |
| CNN + ECA, mean pool | 85.0 | 88.0 | 34.2 | 42.8 |
