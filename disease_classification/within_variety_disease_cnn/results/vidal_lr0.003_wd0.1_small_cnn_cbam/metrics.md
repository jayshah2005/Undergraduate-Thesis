# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.448 ± 0.111 | 0.477 ± 0.158 | 0.445 ± 0.141 | 0.089 ± 0.013 | 0.149 ± 0.026 |
| CNN + CBAM, mean pool | 0.542 ± 0.093 | 0.362 ± 0.107 | 0.563 ± 0.112 | 0.089 ± 0.019 | 0.141 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 12.4 | 13.6 | 124.4 | 99.6 |
| CNN + CBAM, mean pool | 9.4 | 16.6 | 97.8 | 126.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.523 ± 0.045 | 0.525 ± 0.081 | 0.519 ± 0.064 | 0.709 ± 0.026 | 0.601 ± 0.063 |
| CNN + CBAM, mean pool | 0.507 ± 0.045 | 0.497 ± 0.102 | 0.530 ± 0.104 | 0.704 ± 0.020 | 0.578 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 90.8 | 82.2 | 37.0 | 40.0 |
| CNN + CBAM, mean pool | 86.0 | 87.0 | 36.2 | 40.8 |
