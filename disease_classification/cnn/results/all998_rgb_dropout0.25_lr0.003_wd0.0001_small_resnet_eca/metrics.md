# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.617 ± 0.005 | 0.863 ± 0.020 | 0.533 ± 0.011 | 0.389 ± 0.003 | 0.536 ± 0.006 |
| small ResNet + ECA, mean pool | 0.607 ± 0.017 | 0.846 ± 0.028 | 0.524 ± 0.027 | 0.381 ± 0.011 | 0.525 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 220.8 | 35.2 | 346.8 | 395.2 |
| small ResNet + ECA, mean pool | 216.6 | 39.4 | 353.0 | 389.0 |
