# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.602 ± 0.016 | 0.877 ± 0.021 | 0.508 ± 0.027 | 0.381 ± 0.009 | 0.531 ± 0.007 |
| small ResNet + ECA, mean pool | 0.613 ± 0.013 | 0.852 ± 0.011 | 0.530 ± 0.016 | 0.385 ± 0.009 | 0.530 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 224.6 | 31.4 | 365.4 | 376.6 |
| small ResNet + ECA, mean pool | 218.0 | 38.0 | 348.4 | 393.6 |
