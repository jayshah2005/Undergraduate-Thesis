# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.593 ± 0.013 | 0.835 ± 0.043 | 0.509 ± 0.021 | 0.370 ± 0.011 | 0.512 ± 0.016 |
| small ResNet, mean pool | 0.590 ± 0.020 | 0.847 ± 0.029 | 0.501 ± 0.031 | 0.370 ± 0.011 | 0.514 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 213.8 | 42.2 | 364.4 | 377.6 |
| small ResNet, mean pool | 216.8 | 39.2 | 370.4 | 371.6 |
