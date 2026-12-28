# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.600 ± 0.017 | 0.859 ± 0.017 | 0.511 ± 0.024 | 0.378 ± 0.011 | 0.525 ± 0.012 |
| small ResNet, mean pool | 0.594 ± 0.029 | 0.873 ± 0.040 | 0.497 ± 0.052 | 0.376 ± 0.015 | 0.524 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 220.0 | 36.0 | 363.0 | 379.0 |
| small ResNet, mean pool | 223.4 | 32.6 | 373.0 | 369.0 |
