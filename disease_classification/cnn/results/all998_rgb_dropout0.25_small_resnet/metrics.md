# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.595 ± 0.013 | 0.855 ± 0.030 | 0.505 ± 0.015 | 0.374 ± 0.011 | 0.520 ± 0.015 |
| small ResNet, mean pool | 0.597 ± 0.025 | 0.864 ± 0.026 | 0.505 ± 0.040 | 0.376 ± 0.014 | 0.524 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 219.0 | 37.0 | 367.2 | 374.8 |
| small ResNet, mean pool | 221.2 | 34.8 | 367.4 | 374.6 |
