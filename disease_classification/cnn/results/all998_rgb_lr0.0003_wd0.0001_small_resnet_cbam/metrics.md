# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.618 ± 0.017 | 0.835 ± 0.023 | 0.544 ± 0.029 | 0.387 ± 0.010 | 0.529 ± 0.007 |
| small ResNet + CBAM, mean pool | 0.612 ± 0.013 | 0.854 ± 0.009 | 0.529 ± 0.019 | 0.385 ± 0.009 | 0.531 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 213.8 | 42.2 | 338.6 | 403.4 |
| small ResNet + CBAM, mean pool | 218.6 | 37.4 | 349.6 | 392.4 |
