# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.574 ± 0.019 | 0.844 ± 0.019 | 0.481 ± 0.031 | 0.360 ± 0.009 | 0.504 ± 0.007 |
| CNN + CBAM, mean pool | 0.604 ± 0.010 | 0.827 ± 0.056 | 0.527 ± 0.031 | 0.376 ± 0.005 | 0.517 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 216.0 | 40.0 | 385.2 | 356.8 |
| CNN + CBAM, mean pool | 211.8 | 44.2 | 351.0 | 391.0 |
