# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.609 ± 0.015 | 0.866 ± 0.027 | 0.520 ± 0.023 | 0.384 ± 0.010 | 0.532 ± 0.012 |
| small ResNet, mean pool | 0.598 ± 0.014 | 0.851 ± 0.016 | 0.511 ± 0.022 | 0.375 ± 0.008 | 0.521 ± 0.006 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 221.8 | 34.2 | 356.4 | 385.6 |
| small ResNet, mean pool | 217.8 | 38.2 | 363.0 | 379.0 |
