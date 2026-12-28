# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.595 ± 0.022 | 0.848 ± 0.034 | 0.507 ± 0.036 | 0.373 ± 0.013 | 0.518 ± 0.014 |
| small ResNet, mean pool | 0.607 ± 0.022 | 0.826 ± 0.041 | 0.531 ± 0.043 | 0.379 ± 0.010 | 0.519 ± 0.004 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 217.2 | 38.8 | 365.8 | 376.2 |
| small ResNet, mean pool | 211.4 | 44.6 | 348.0 | 394.0 |
