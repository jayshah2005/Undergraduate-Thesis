# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.611 ± 0.021 | 0.848 ± 0.042 | 0.530 ± 0.039 | 0.384 ± 0.012 | 0.528 ± 0.012 |
| small ResNet + ECA, mean pool | 0.613 ± 0.021 | 0.853 ± 0.026 | 0.530 ± 0.034 | 0.386 ± 0.013 | 0.531 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 217.0 | 39.0 | 349.0 | 393.0 |
| small ResNet + ECA, mean pool | 218.4 | 37.6 | 348.6 | 393.4 |
