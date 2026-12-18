# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.628 ± 0.034 | 0.802 ± 0.016 | 0.569 ± 0.041 | 0.392 ± 0.026 | 0.526 ± 0.027 |
| small ResNet, mean pool | 0.652 ± 0.021 | 0.748 ± 0.062 | 0.619 ± 0.027 | 0.404 ± 0.022 | 0.524 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 205.2 | 50.8 | 320.0 | 422.0 |
| small ResNet, mean pool | 191.4 | 64.6 | 282.6 | 459.4 |
