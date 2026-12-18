# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.462 ± 0.140 | 0.446 ± 0.135 | 0.464 ± 0.170 | 0.089 ± 0.014 | 0.147 ± 0.021 |
| CNN + ECA, mean pool | 0.567 ± 0.152 | 0.369 ± 0.114 | 0.590 ± 0.179 | 0.107 ± 0.042 | 0.157 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 11.6 | 14.4 | 120.0 | 104.0 |
| CNN + ECA, mean pool | 9.6 | 16.4 | 91.8 | 132.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.455 ± 0.025 | 0.425 ± 0.043 | 0.522 ± 0.023 | 0.666 ± 0.016 | 0.518 ± 0.037 |
| CNN + ECA, mean pool | 0.499 ± 0.028 | 0.479 ± 0.034 | 0.545 ± 0.040 | 0.703 ± 0.025 | 0.569 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 73.6 | 99.4 | 36.8 | 40.2 |
| CNN + ECA, mean pool | 82.8 | 90.2 | 35.0 | 42.0 |
