# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.616 ± 0.038 | 0.853 ± 0.061 | 0.534 ± 0.067 | 0.389 ± 0.023 | 0.533 ± 0.018 |
| small ResNet, mean pool | 0.638 ± 0.018 | 0.777 ± 0.059 | 0.590 ± 0.016 | 0.395 ± 0.019 | 0.524 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 218.4 | 37.6 | 345.8 | 396.2 |
| small ResNet, mean pool | 199.0 | 57.0 | 304.2 | 437.8 |
