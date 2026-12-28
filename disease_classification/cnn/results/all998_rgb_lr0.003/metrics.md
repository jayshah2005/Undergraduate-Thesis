# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.570 ± 0.030 | 0.845 ± 0.036 | 0.475 ± 0.051 | 0.358 ± 0.014 | 0.502 ± 0.011 |
| CNN, mean pool | 0.591 ± 0.018 | 0.838 ± 0.011 | 0.505 ± 0.028 | 0.369 ± 0.011 | 0.512 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 216.4 | 39.6 | 389.6 | 352.4 |
| CNN, mean pool | 214.4 | 41.6 | 367.0 | 375.0 |
