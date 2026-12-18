# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.445 ± 0.122 | 0.392 ± 0.201 | 0.451 ± 0.158 | 0.073 ± 0.021 | 0.121 ± 0.039 |
| CNN + ECA, mean pool | 0.430 ± 0.122 | 0.500 ± 0.112 | 0.422 ± 0.149 | 0.092 ± 0.007 | 0.154 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 10.2 | 15.8 | 123.0 | 101.0 |
| CNN + ECA, mean pool | 13.0 | 13.0 | 129.4 | 94.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.503 ± 0.021 | 0.480 ± 0.029 | 0.556 ± 0.097 | 0.711 ± 0.038 | 0.572 ± 0.018 |
| CNN + ECA, mean pool | 0.527 ± 0.030 | 0.508 ± 0.068 | 0.571 ± 0.059 | 0.727 ± 0.004 | 0.595 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 83.0 | 90.0 | 34.2 | 42.8 |
| CNN + ECA, mean pool | 87.8 | 85.2 | 33.0 | 44.0 |
