# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.608 ± 0.011 | 0.866 ± 0.030 | 0.519 ± 0.023 | 0.383 ± 0.005 | 0.531 ± 0.006 |
| small ResNet + ECA, mean pool | 0.591 ± 0.016 | 0.855 ± 0.026 | 0.501 ± 0.028 | 0.371 ± 0.009 | 0.518 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 221.6 | 34.4 | 356.8 | 385.2 |
| small ResNet + ECA, mean pool | 218.8 | 37.2 | 370.6 | 371.4 |
