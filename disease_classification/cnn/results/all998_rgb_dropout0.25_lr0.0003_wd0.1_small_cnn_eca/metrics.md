# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.615 ± 0.021 | 0.855 ± 0.054 | 0.532 ± 0.040 | 0.387 ± 0.012 | 0.532 ± 0.015 |
| CNN + ECA, mean pool | 0.630 ± 0.011 | 0.847 ± 0.030 | 0.555 ± 0.020 | 0.397 ± 0.008 | 0.540 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 218.8 | 37.2 | 347.2 | 394.8 |
| CNN + ECA, mean pool | 216.8 | 39.2 | 330.0 | 412.0 |
