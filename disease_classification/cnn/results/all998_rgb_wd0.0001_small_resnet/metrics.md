# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.597 ± 0.026 | 0.834 ± 0.025 | 0.516 ± 0.035 | 0.373 ± 0.018 | 0.516 ± 0.019 |
| small ResNet, mean pool | 0.597 ± 0.019 | 0.842 ± 0.035 | 0.513 ± 0.034 | 0.374 ± 0.011 | 0.518 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 213.6 | 42.4 | 359.4 | 382.6 |
| small ResNet, mean pool | 215.6 | 40.4 | 361.6 | 380.4 |
