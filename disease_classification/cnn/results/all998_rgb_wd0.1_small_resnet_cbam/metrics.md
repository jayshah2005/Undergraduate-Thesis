# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.619 ± 0.016 | 0.857 ± 0.007 | 0.537 ± 0.024 | 0.390 ± 0.010 | 0.536 ± 0.009 |
| small ResNet + CBAM, mean pool | 0.609 ± 0.019 | 0.848 ± 0.017 | 0.526 ± 0.031 | 0.382 ± 0.011 | 0.527 ± 0.007 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 219.4 | 36.6 | 343.2 | 398.8 |
| small ResNet + CBAM, mean pool | 217.2 | 38.8 | 351.6 | 390.4 |
