# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.598 ± 0.019 | 0.834 ± 0.054 | 0.516 ± 0.041 | 0.373 ± 0.009 | 0.515 ± 0.011 |
| small ResNet, mean pool | 0.603 ± 0.009 | 0.849 ± 0.016 | 0.518 ± 0.013 | 0.378 ± 0.006 | 0.523 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 213.6 | 42.4 | 358.8 | 383.2 |
| small ResNet, mean pool | 217.4 | 38.6 | 357.4 | 384.6 |
