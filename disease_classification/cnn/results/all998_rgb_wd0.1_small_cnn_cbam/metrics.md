# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.603 ± 0.024 | 0.841 ± 0.024 | 0.521 ± 0.035 | 0.378 ± 0.015 | 0.521 ± 0.015 |
| CNN + CBAM, mean pool | 0.615 ± 0.026 | 0.813 ± 0.044 | 0.547 ± 0.048 | 0.383 ± 0.015 | 0.521 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 215.4 | 40.6 | 355.2 | 386.8 |
| CNN + CBAM, mean pool | 208.2 | 47.8 | 336.0 | 406.0 |
