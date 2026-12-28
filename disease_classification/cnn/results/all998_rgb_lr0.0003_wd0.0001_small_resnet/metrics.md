# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.605 ± 0.008 | 0.840 ± 0.041 | 0.524 ± 0.013 | 0.378 ± 0.008 | 0.521 ± 0.015 |
| small ResNet, mean pool | 0.615 ± 0.011 | 0.837 ± 0.024 | 0.539 ± 0.013 | 0.385 ± 0.009 | 0.527 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 215.0 | 41.0 | 353.4 | 388.6 |
| small ResNet, mean pool | 214.2 | 41.8 | 342.0 | 400.0 |
