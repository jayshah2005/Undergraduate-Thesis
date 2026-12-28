# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.601 ± 0.015 | 0.855 ± 0.026 | 0.514 ± 0.027 | 0.378 ± 0.008 | 0.524 ± 0.005 |
| small ResNet + ECA, mean pool | 0.608 ± 0.029 | 0.859 ± 0.019 | 0.522 ± 0.041 | 0.383 ± 0.019 | 0.530 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 218.8 | 37.2 | 360.8 | 381.2 |
| small ResNet + ECA, mean pool | 220.0 | 36.0 | 355.0 | 387.0 |
