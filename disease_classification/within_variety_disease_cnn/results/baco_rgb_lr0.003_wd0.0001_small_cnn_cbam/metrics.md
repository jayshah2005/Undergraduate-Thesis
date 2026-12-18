# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.529 ± 0.070 | 0.591 ± 0.128 | 0.482 ± 0.118 | 0.466 ± 0.060 | 0.517 ± 0.076 |
| CNN + CBAM, mean pool | 0.507 ± 0.054 | 0.503 ± 0.137 | 0.511 ± 0.064 | 0.434 ± 0.060 | 0.463 ± 0.088 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 63.2 | 43.8 | 73.0 | 68.0 |
| CNN + CBAM, mean pool | 53.8 | 53.2 | 69.0 | 72.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.498 ± 0.017 | 0.308 ± 0.050 | 0.726 ± 0.076 | 0.578 ± 0.043 | 0.399 ± 0.038 |
| CNN + CBAM, mean pool | 0.523 ± 0.038 | 0.369 ± 0.100 | 0.708 ± 0.077 | 0.601 ± 0.044 | 0.451 ± 0.089 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 41.6 | 93.4 | 31.0 | 82.0 |
| CNN + CBAM, mean pool | 49.8 | 85.2 | 33.0 | 80.0 |
