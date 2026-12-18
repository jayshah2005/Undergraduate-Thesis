# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.449 ± 0.112 | 0.477 ± 0.114 | 0.446 ± 0.134 | 0.092 ± 0.016 | 0.153 ± 0.026 |
| CNN + ECA, mean pool | 0.504 ± 0.116 | 0.377 ± 0.137 | 0.519 ± 0.143 | 0.083 ± 0.013 | 0.134 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 12.4 | 13.6 | 124.2 | 99.8 |
| CNN + ECA, mean pool | 9.8 | 16.2 | 107.8 | 116.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.483 ± 0.051 | 0.459 ± 0.080 | 0.538 ± 0.074 | 0.689 ± 0.037 | 0.549 ± 0.067 |
| CNN + ECA, mean pool | 0.520 ± 0.053 | 0.524 ± 0.098 | 0.512 ± 0.050 | 0.704 ± 0.020 | 0.598 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 79.4 | 93.6 | 35.6 | 41.4 |
| CNN + ECA, mean pool | 90.6 | 82.4 | 37.6 | 39.4 |
