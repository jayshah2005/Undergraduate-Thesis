# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.620 ± 0.013 | 0.847 ± 0.023 | 0.541 ± 0.015 | 0.389 ± 0.010 | 0.533 ± 0.013 |
| CNN + CBAM, mean pool | 0.625 ± 0.023 | 0.838 ± 0.030 | 0.551 ± 0.039 | 0.393 ± 0.014 | 0.534 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 216.8 | 39.2 | 340.4 | 401.6 |
| CNN + CBAM, mean pool | 214.6 | 41.4 | 332.8 | 409.2 |
