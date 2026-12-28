# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.595 ± 0.028 | 0.863 ± 0.026 | 0.502 ± 0.041 | 0.375 ± 0.017 | 0.522 ± 0.016 |
| small ResNet + CBAM, mean pool | 0.607 ± 0.020 | 0.864 ± 0.024 | 0.518 ± 0.034 | 0.382 ± 0.011 | 0.530 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 220.8 | 35.2 | 369.2 | 372.8 |
| small ResNet + CBAM, mean pool | 221.2 | 34.8 | 357.8 | 384.2 |
