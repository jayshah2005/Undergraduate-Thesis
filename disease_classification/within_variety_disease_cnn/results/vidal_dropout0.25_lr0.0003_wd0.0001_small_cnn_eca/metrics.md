# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.480 ± 0.157 | 0.446 ± 0.140 | 0.484 ± 0.187 | 0.094 ± 0.024 | 0.153 ± 0.035 |
| CNN + ECA, mean pool | 0.574 ± 0.134 | 0.415 ± 0.117 | 0.593 ± 0.160 | 0.112 ± 0.029 | 0.172 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 11.6 | 14.4 | 115.6 | 108.4 |
| CNN + ECA, mean pool | 10.8 | 15.2 | 91.2 | 132.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.454 ± 0.021 | 0.421 ± 0.039 | 0.527 ± 0.030 | 0.666 ± 0.014 | 0.515 ± 0.033 |
| CNN + ECA, mean pool | 0.496 ± 0.042 | 0.474 ± 0.051 | 0.545 ± 0.029 | 0.699 ± 0.033 | 0.565 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 72.8 | 100.2 | 36.4 | 40.6 |
| CNN + ECA, mean pool | 82.0 | 91.0 | 35.0 | 42.0 |
