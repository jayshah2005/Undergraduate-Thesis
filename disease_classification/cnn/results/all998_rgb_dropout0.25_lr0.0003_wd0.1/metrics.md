# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.617 ± 0.010 | 0.879 ± 0.019 | 0.527 ± 0.015 | 0.391 ± 0.008 | 0.541 ± 0.009 |
| CNN, mean pool | 0.618 ± 0.024 | 0.838 ± 0.030 | 0.542 ± 0.039 | 0.387 ± 0.015 | 0.530 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 225.0 | 31.0 | 351.0 | 391.0 |
| CNN, mean pool | 214.6 | 41.4 | 340.2 | 401.8 |
