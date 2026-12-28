# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.616 ± 0.028 | 0.845 ± 0.033 | 0.537 ± 0.039 | 0.387 ± 0.020 | 0.530 ± 0.021 |
| small ResNet + CBAM, mean pool | 0.604 ± 0.016 | 0.852 ± 0.026 | 0.519 ± 0.025 | 0.379 ± 0.010 | 0.525 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 216.2 | 39.8 | 343.8 | 398.2 |
| small ResNet + CBAM, mean pool | 218.2 | 37.8 | 357.2 | 384.8 |
