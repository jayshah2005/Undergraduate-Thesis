# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.604 ± 0.035 | 0.844 ± 0.049 | 0.522 ± 0.051 | 0.379 ± 0.025 | 0.523 ± 0.026 |
| small ResNet, mean pool | 0.605 ± 0.005 | 0.835 ± 0.012 | 0.525 ± 0.009 | 0.378 ± 0.004 | 0.520 ± 0.004 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 216.0 | 40.0 | 355.0 | 387.0 |
| small ResNet, mean pool | 213.8 | 42.2 | 352.4 | 389.6 |
