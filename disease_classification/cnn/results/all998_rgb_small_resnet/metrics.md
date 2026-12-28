# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.601 ± 0.023 | 0.854 ± 0.020 | 0.514 ± 0.036 | 0.378 ± 0.015 | 0.524 ± 0.012 |
| small ResNet, mean pool | 0.615 ± 0.014 | 0.833 ± 0.048 | 0.540 ± 0.034 | 0.385 ± 0.005 | 0.526 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 218.6 | 37.4 | 360.6 | 381.4 |
| small ResNet, mean pool | 213.2 | 42.8 | 341.4 | 400.6 |
