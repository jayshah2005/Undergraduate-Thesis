# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.617 ± 0.023 | 0.823 ± 0.020 | 0.546 ± 0.033 | 0.385 ± 0.016 | 0.525 ± 0.015 |
| CNN + CBAM, mean pool | 0.621 ± 0.007 | 0.828 ± 0.037 | 0.549 ± 0.020 | 0.388 ± 0.004 | 0.528 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 210.8 | 45.2 | 337.2 | 404.8 |
| CNN + CBAM, mean pool | 212.0 | 44.0 | 334.6 | 407.4 |
