# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.513 ± 0.049 | 0.316 ± 0.161 | 0.700 ± 0.106 | 0.483 ± 0.079 | 0.370 ± 0.147 |
| CNN + CBAM, mean pool | 0.514 ± 0.024 | 0.344 ± 0.170 | 0.675 ± 0.160 | 0.503 ± 0.048 | 0.389 ± 0.128 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 38.6 | 83.4 | 38.4 | 89.6 |
| CNN + CBAM, mean pool | 42.0 | 80.0 | 41.6 | 86.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.631 ± 0.023 | 0.414 ± 0.118 | 0.749 ± 0.058 | 0.469 ± 0.044 | 0.435 ± 0.082 |
| CNN + CBAM, mean pool | 0.614 ± 0.052 | 0.473 ± 0.040 | 0.690 ± 0.084 | 0.460 ± 0.060 | 0.464 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 36.4 | 51.6 | 40.6 | 121.4 |
| CNN + CBAM, mean pool | 41.6 | 46.4 | 50.2 | 111.8 |
