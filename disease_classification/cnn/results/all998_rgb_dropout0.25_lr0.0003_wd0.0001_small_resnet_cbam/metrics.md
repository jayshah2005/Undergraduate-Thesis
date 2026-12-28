# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.626 ± 0.018 | 0.855 ± 0.025 | 0.547 ± 0.030 | 0.395 ± 0.011 | 0.540 ± 0.009 |
| small ResNet + CBAM, mean pool | 0.615 ± 0.016 | 0.849 ± 0.004 | 0.535 ± 0.022 | 0.387 ± 0.010 | 0.531 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 218.8 | 37.2 | 335.8 | 406.2 |
| small ResNet + CBAM, mean pool | 217.4 | 38.6 | 345.4 | 396.6 |
