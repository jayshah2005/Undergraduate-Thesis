# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.589 ± 0.027 | 0.875 ± 0.022 | 0.490 ± 0.033 | 0.372 ± 0.017 | 0.522 ± 0.020 |
| small ResNet + CBAM, mean pool | 0.609 ± 0.011 | 0.841 ± 0.034 | 0.529 ± 0.020 | 0.381 ± 0.008 | 0.525 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 224.0 | 32.0 | 378.4 | 363.6 |
| small ResNet + CBAM, mean pool | 215.4 | 40.6 | 349.8 | 392.2 |
