# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.604 ± 0.017 | 0.840 ± 0.041 | 0.523 ± 0.027 | 0.378 ± 0.012 | 0.521 ± 0.016 |
| CNN + ECA, mean pool | 0.602 ± 0.020 | 0.844 ± 0.030 | 0.518 ± 0.033 | 0.377 ± 0.011 | 0.521 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 215.0 | 41.0 | 353.8 | 388.2 |
| CNN + ECA, mean pool | 216.0 | 40.0 | 357.6 | 384.4 |
