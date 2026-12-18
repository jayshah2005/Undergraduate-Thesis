# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.669 ± 0.016 | 0.609 ± 0.027 | 0.775 ± 0.034 | 0.828 ± 0.020 | 0.702 ± 0.018 |
| CNN + CBAM, mean pool | 0.663 ± 0.020 | 0.619 ± 0.043 | 0.740 ± 0.066 | 0.809 ± 0.031 | 0.700 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 388.2 | 248.8 | 81.2 | 279.8 |
| CNN + CBAM, mean pool | 394.4 | 242.6 | 94.0 | 267.0 |
