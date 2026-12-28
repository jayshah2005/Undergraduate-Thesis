# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.593 ± 0.018 | 0.849 ± 0.024 | 0.505 ± 0.023 | 0.372 ± 0.013 | 0.517 ± 0.015 |
| small ResNet, mean pool | 0.600 ± 0.016 | 0.863 ± 0.032 | 0.510 ± 0.030 | 0.378 ± 0.008 | 0.525 ± 0.007 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 217.4 | 38.6 | 367.4 | 374.6 |
| small ResNet, mean pool | 220.8 | 35.2 | 363.8 | 378.2 |
