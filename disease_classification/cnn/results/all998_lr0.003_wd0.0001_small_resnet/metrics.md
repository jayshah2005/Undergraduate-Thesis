# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.616 ± 0.027 | 0.834 ± 0.112 | 0.541 ± 0.069 | 0.386 ± 0.012 | 0.526 ± 0.027 |
| small ResNet, mean pool | 0.618 ± 0.046 | 0.776 ± 0.030 | 0.564 ± 0.061 | 0.382 ± 0.034 | 0.512 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 213.6 | 42.4 | 340.8 | 401.2 |
| small ResNet, mean pool | 198.6 | 57.4 | 323.6 | 418.4 |
