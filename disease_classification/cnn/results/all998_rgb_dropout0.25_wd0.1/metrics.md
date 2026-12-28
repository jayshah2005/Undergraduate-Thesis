# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.605 ± 0.015 | 0.834 ± 0.016 | 0.525 ± 0.018 | 0.378 ± 0.011 | 0.520 ± 0.012 |
| CNN, mean pool | 0.599 ± 0.028 | 0.845 ± 0.030 | 0.515 ± 0.046 | 0.376 ± 0.016 | 0.520 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 213.6 | 42.4 | 352.2 | 389.8 |
| CNN, mean pool | 216.2 | 39.8 | 360.2 | 381.8 |
