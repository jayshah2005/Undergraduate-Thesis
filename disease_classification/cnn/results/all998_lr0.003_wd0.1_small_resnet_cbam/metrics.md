# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.643 ± 0.048 | 0.848 ± 0.038 | 0.573 ± 0.055 | 0.408 ± 0.037 | 0.551 ± 0.041 |
| small ResNet + CBAM, mean pool | 0.659 ± 0.013 | 0.751 ± 0.046 | 0.627 ± 0.022 | 0.410 ± 0.012 | 0.530 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 217.0 | 39.0 | 317.0 | 425.0 |
| small ResNet + CBAM, mean pool | 192.2 | 63.8 | 277.0 | 465.0 |
