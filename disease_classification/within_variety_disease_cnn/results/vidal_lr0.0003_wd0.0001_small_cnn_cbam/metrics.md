# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.507 ± 0.083 | 0.377 ± 0.126 | 0.522 ± 0.098 | 0.084 ± 0.024 | 0.137 ± 0.038 |
| CNN + CBAM, mean pool | 0.458 ± 0.130 | 0.492 ± 0.171 | 0.454 ± 0.158 | 0.095 ± 0.026 | 0.158 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9.8 | 16.2 | 107.0 | 117.0 |
| CNN + CBAM, mean pool | 12.8 | 13.2 | 122.4 | 101.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.519 ± 0.054 | 0.513 ± 0.092 | 0.532 ± 0.056 | 0.709 ± 0.028 | 0.593 ± 0.073 |
| CNN + CBAM, mean pool | 0.535 ± 0.049 | 0.525 ± 0.096 | 0.558 ± 0.081 | 0.727 ± 0.026 | 0.606 ± 0.071 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 88.8 | 84.2 | 36.0 | 41.0 |
| CNN + CBAM, mean pool | 90.8 | 82.2 | 34.0 | 43.0 |
