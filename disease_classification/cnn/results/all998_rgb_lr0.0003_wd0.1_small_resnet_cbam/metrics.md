# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.615 ± 0.019 | 0.856 ± 0.013 | 0.531 ± 0.030 | 0.387 ± 0.013 | 0.533 ± 0.010 |
| small ResNet + CBAM, mean pool | 0.629 ± 0.015 | 0.844 ± 0.013 | 0.555 ± 0.023 | 0.396 ± 0.011 | 0.539 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 219.2 | 36.8 | 347.8 | 394.2 |
| small ResNet + CBAM, mean pool | 216.0 | 40.0 | 330.0 | 412.0 |
