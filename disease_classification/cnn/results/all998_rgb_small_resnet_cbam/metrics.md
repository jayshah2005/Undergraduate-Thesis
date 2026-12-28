# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.622 ± 0.027 | 0.845 ± 0.033 | 0.544 ± 0.045 | 0.391 ± 0.016 | 0.534 ± 0.013 |
| small ResNet + CBAM, mean pool | 0.614 ± 0.019 | 0.848 ± 0.022 | 0.534 ± 0.028 | 0.386 ± 0.013 | 0.530 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 216.4 | 39.6 | 338.0 | 404.0 |
| small ResNet + CBAM, mean pool | 217.0 | 39.0 | 346.0 | 396.0 |
