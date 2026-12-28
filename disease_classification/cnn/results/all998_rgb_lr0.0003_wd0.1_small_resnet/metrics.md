# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.597 ± 0.025 | 0.860 ± 0.017 | 0.507 ± 0.029 | 0.376 ± 0.017 | 0.523 ± 0.019 |
| small ResNet, mean pool | 0.603 ± 0.007 | 0.850 ± 0.013 | 0.518 ± 0.009 | 0.378 ± 0.006 | 0.524 ± 0.007 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 220.2 | 35.8 | 366.0 | 376.0 |
| small ResNet, mean pool | 217.6 | 38.4 | 357.6 | 384.4 |
