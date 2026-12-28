# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.636 ± 0.022 | 0.850 ± 0.034 | 0.562 ± 0.022 | 0.401 ± 0.018 | 0.545 ± 0.023 |
| CNN + CBAM, mean pool | 0.648 ± 0.013 | 0.787 ± 0.036 | 0.600 ± 0.028 | 0.405 ± 0.008 | 0.534 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 217.6 | 38.4 | 325.2 | 416.8 |
| CNN + CBAM, mean pool | 201.4 | 54.6 | 296.6 | 445.4 |
