# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.636 ± 0.018 | 0.817 ± 0.044 | 0.573 ± 0.018 | 0.398 ± 0.017 | 0.535 ± 0.024 |
| small ResNet, mean pool | 0.638 ± 0.018 | 0.768 ± 0.049 | 0.594 ± 0.030 | 0.395 ± 0.015 | 0.521 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 209.2 | 46.8 | 316.8 | 425.2 |
| small ResNet, mean pool | 196.6 | 59.4 | 301.4 | 440.6 |
