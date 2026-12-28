# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.615 ± 0.017 | 0.865 ± 0.022 | 0.529 ± 0.030 | 0.388 ± 0.010 | 0.536 ± 0.007 |
| small ResNet + CBAM, mean pool | 0.616 ± 0.018 | 0.852 ± 0.020 | 0.535 ± 0.028 | 0.387 ± 0.011 | 0.532 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 221.4 | 34.6 | 349.4 | 392.6 |
| small ResNet + CBAM, mean pool | 218.0 | 38.0 | 345.4 | 396.6 |
