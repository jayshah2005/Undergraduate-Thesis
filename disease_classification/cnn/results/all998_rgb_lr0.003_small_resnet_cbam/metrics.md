# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.603 ± 0.029 | 0.864 ± 0.028 | 0.513 ± 0.047 | 0.381 ± 0.017 | 0.528 ± 0.014 |
| small ResNet + CBAM, mean pool | 0.611 ± 0.009 | 0.859 ± 0.009 | 0.526 ± 0.015 | 0.385 ± 0.006 | 0.531 ± 0.004 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 221.2 | 34.8 | 361.0 | 381.0 |
| small ResNet + CBAM, mean pool | 219.8 | 36.2 | 352.0 | 390.0 |
