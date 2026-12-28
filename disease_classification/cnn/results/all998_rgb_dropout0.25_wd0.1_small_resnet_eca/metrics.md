# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.610 ± 0.014 | 0.830 ± 0.027 | 0.533 ± 0.022 | 0.381 ± 0.010 | 0.522 ± 0.012 |
| small ResNet + ECA, mean pool | 0.607 ± 0.021 | 0.866 ± 0.020 | 0.518 ± 0.035 | 0.383 ± 0.011 | 0.531 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 212.6 | 43.4 | 346.2 | 395.8 |
| small ResNet + ECA, mean pool | 221.8 | 34.2 | 357.6 | 384.4 |
