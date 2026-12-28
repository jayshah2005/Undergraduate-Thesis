# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.609 ± 0.010 | 0.877 ± 0.015 | 0.517 ± 0.018 | 0.385 ± 0.006 | 0.535 ± 0.004 |
| small ResNet + ECA, mean pool | 0.619 ± 0.017 | 0.850 ± 0.038 | 0.539 ± 0.031 | 0.389 ± 0.010 | 0.534 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 224.4 | 31.6 | 358.2 | 383.8 |
| small ResNet + ECA, mean pool | 217.6 | 38.4 | 342.0 | 400.0 |
