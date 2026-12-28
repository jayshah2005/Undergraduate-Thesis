# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.607 ± 0.010 | 0.887 ± 0.020 | 0.510 ± 0.017 | 0.385 ± 0.006 | 0.536 ± 0.007 |
| small ResNet + ECA, mean pool | 0.613 ± 0.019 | 0.855 ± 0.037 | 0.530 ± 0.032 | 0.386 ± 0.012 | 0.532 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 227.0 | 29.0 | 363.4 | 378.6 |
| small ResNet + ECA, mean pool | 219.0 | 37.0 | 349.0 | 393.0 |
