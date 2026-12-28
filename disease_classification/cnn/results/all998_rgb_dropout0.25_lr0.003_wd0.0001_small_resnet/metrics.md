# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.597 ± 0.024 | 0.827 ± 0.044 | 0.517 ± 0.040 | 0.372 ± 0.015 | 0.513 ± 0.016 |
| small ResNet, mean pool | 0.595 ± 0.010 | 0.845 ± 0.021 | 0.509 ± 0.015 | 0.373 ± 0.007 | 0.517 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 211.8 | 44.2 | 358.4 | 383.6 |
| small ResNet, mean pool | 216.4 | 39.6 | 364.4 | 377.6 |
