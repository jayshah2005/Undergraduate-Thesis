# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.386 ± 0.074 | 0.462 ± 0.105 | 0.378 ± 0.094 | 0.079 ± 0.008 | 0.134 ± 0.017 |
| CNN + ECA, mean pool | 0.463 ± 0.112 | 0.377 ± 0.129 | 0.473 ± 0.139 | 0.076 ± 0.012 | 0.126 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 12.0 | 14.0 | 139.4 | 84.6 |
| CNN + ECA, mean pool | 9.8 | 16.2 | 118.0 | 106.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.459 ± 0.055 | 0.423 ± 0.115 | 0.540 ± 0.091 | 0.669 ± 0.036 | 0.513 ± 0.100 |
| CNN + ECA, mean pool | 0.482 ± 0.037 | 0.440 ± 0.084 | 0.574 ± 0.071 | 0.698 ± 0.011 | 0.537 ± 0.066 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 73.2 | 99.8 | 35.4 | 41.6 |
| CNN + ECA, mean pool | 76.2 | 96.8 | 32.8 | 44.2 |
