# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.635 ± 0.022 | 0.809 ± 0.071 | 0.575 ± 0.048 | 0.397 ± 0.013 | 0.532 ± 0.018 |
| small ResNet, mean pool | 0.632 ± 0.041 | 0.801 ± 0.055 | 0.574 ± 0.059 | 0.395 ± 0.032 | 0.528 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 207.2 | 48.8 | 315.6 | 426.4 |
| small ResNet, mean pool | 205.0 | 51.0 | 316.4 | 425.6 |
