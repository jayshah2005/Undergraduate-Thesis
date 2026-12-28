# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.613 ± 0.020 | 0.822 ± 0.028 | 0.540 ± 0.031 | 0.382 ± 0.013 | 0.521 ± 0.013 |
| CNN + CBAM, mean pool | 0.606 ± 0.016 | 0.831 ± 0.044 | 0.529 ± 0.033 | 0.378 ± 0.008 | 0.520 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 210.4 | 45.6 | 341.0 | 401.0 |
| CNN + CBAM, mean pool | 212.8 | 43.2 | 349.8 | 392.2 |
