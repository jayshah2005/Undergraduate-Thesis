# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.610 ± 0.013 | 0.855 ± 0.026 | 0.525 ± 0.024 | 0.383 ± 0.007 | 0.529 ± 0.007 |
| small ResNet + ECA, mean pool | 0.604 ± 0.010 | 0.870 ± 0.012 | 0.513 ± 0.015 | 0.381 ± 0.006 | 0.530 ± 0.006 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 219.0 | 37.0 | 352.4 | 389.6 |
| small ResNet + ECA, mean pool | 222.8 | 33.2 | 361.6 | 380.4 |
