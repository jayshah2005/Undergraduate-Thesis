# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.499 ± 0.095 | 0.392 ± 0.162 | 0.512 ± 0.120 | 0.083 ± 0.021 | 0.136 ± 0.039 |
| CNN + CBAM, mean pool | 0.469 ± 0.166 | 0.462 ± 0.163 | 0.470 ± 0.199 | 0.095 ± 0.034 | 0.155 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 10.2 | 15.8 | 109.4 | 114.6 |
| CNN + CBAM, mean pool | 12.0 | 14.0 | 118.8 | 105.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.472 ± 0.030 | 0.429 ± 0.015 | 0.569 ± 0.079 | 0.692 ± 0.045 | 0.529 ± 0.021 |
| CNN + CBAM, mean pool | 0.528 ± 0.057 | 0.523 ± 0.098 | 0.540 ± 0.045 | 0.716 ± 0.026 | 0.601 ± 0.075 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 74.2 | 98.8 | 33.2 | 43.8 |
| CNN + CBAM, mean pool | 90.4 | 82.6 | 35.4 | 41.6 |
