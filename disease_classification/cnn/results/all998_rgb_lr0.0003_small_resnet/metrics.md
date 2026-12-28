# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.595 ± 0.022 | 0.863 ± 0.029 | 0.503 ± 0.031 | 0.375 ± 0.015 | 0.523 ± 0.016 |
| small ResNet, mean pool | 0.612 ± 0.007 | 0.852 ± 0.018 | 0.529 ± 0.013 | 0.384 ± 0.005 | 0.529 ± 0.006 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 221.0 | 35.0 | 369.0 | 373.0 |
| small ResNet, mean pool | 218.0 | 38.0 | 349.6 | 392.4 |
