# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.412 ± 0.105 | 0.462 ± 0.163 | 0.406 ± 0.134 | 0.081 ± 0.017 | 0.138 ± 0.030 |
| CNN + CBAM, mean pool | 0.552 ± 0.128 | 0.285 ± 0.126 | 0.583 ± 0.154 | 0.073 ± 0.017 | 0.114 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 12.0 | 14.0 | 133.0 | 91.0 |
| CNN + CBAM, mean pool | 7.4 | 18.6 | 93.4 | 130.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.500 ± 0.035 | 0.480 ± 0.068 | 0.545 ± 0.072 | 0.703 ± 0.026 | 0.568 ± 0.051 |
| CNN + CBAM, mean pool | 0.468 ± 0.035 | 0.409 ± 0.088 | 0.600 ± 0.118 | 0.701 ± 0.036 | 0.511 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 83.0 | 90.0 | 35.0 | 42.0 |
| CNN + CBAM, mean pool | 70.8 | 102.2 | 30.8 | 46.2 |
