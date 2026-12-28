# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.595 ± 0.014 | 0.863 ± 0.034 | 0.502 ± 0.027 | 0.375 ± 0.008 | 0.522 ± 0.009 |
| small ResNet, mean pool | 0.601 ± 0.016 | 0.859 ± 0.021 | 0.512 ± 0.026 | 0.378 ± 0.010 | 0.525 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 221.0 | 35.0 | 369.2 | 372.8 |
| small ResNet, mean pool | 219.8 | 36.2 | 362.2 | 379.8 |
