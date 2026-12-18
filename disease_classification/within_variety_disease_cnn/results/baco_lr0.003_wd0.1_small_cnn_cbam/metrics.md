# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.535 ± 0.035 | 0.559 ± 0.158 | 0.518 ± 0.172 | 0.472 ± 0.023 | 0.502 ± 0.056 |
| CNN + CBAM, mean pool | 0.555 ± 0.061 | 0.568 ± 0.088 | 0.545 ± 0.137 | 0.493 ± 0.054 | 0.523 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 59.8 | 47.2 | 68.0 | 73.0 |
| CNN + CBAM, mean pool | 60.8 | 46.2 | 64.2 | 76.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.503 ± 0.023 | 0.514 ± 0.132 | 0.490 ± 0.133 | 0.546 ± 0.021 | 0.522 ± 0.081 |
| CNN + CBAM, mean pool | 0.504 ± 0.026 | 0.479 ± 0.198 | 0.535 ± 0.183 | 0.549 ± 0.013 | 0.493 ± 0.133 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 69.4 | 65.6 | 57.6 | 55.4 |
| CNN + CBAM, mean pool | 64.6 | 70.4 | 52.6 | 60.4 |
