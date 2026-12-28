# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.591 ± 0.027 | 0.834 ± 0.048 | 0.507 ± 0.042 | 0.369 ± 0.018 | 0.511 ± 0.021 |
| CNN + ECA, mean pool | 0.600 ± 0.030 | 0.818 ± 0.030 | 0.525 ± 0.049 | 0.374 ± 0.017 | 0.513 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 213.4 | 42.6 | 366.0 | 376.0 |
| CNN + ECA, mean pool | 209.4 | 46.6 | 352.2 | 389.8 |
