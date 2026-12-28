# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.595 ± 0.008 | 0.861 ± 0.020 | 0.504 ± 0.015 | 0.374 ± 0.004 | 0.522 ± 0.005 |
| small ResNet + ECA, mean pool | 0.613 ± 0.023 | 0.838 ± 0.037 | 0.535 ± 0.041 | 0.384 ± 0.013 | 0.526 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 220.4 | 35.6 | 368.2 | 373.8 |
| small ResNet + ECA, mean pool | 214.6 | 41.4 | 345.2 | 396.8 |
