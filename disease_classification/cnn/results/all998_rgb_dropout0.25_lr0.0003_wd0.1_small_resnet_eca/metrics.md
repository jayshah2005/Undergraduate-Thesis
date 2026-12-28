# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.602 ± 0.016 | 0.878 ± 0.017 | 0.507 ± 0.023 | 0.381 ± 0.010 | 0.531 ± 0.011 |
| small ResNet + ECA, mean pool | 0.623 ± 0.015 | 0.849 ± 0.029 | 0.544 ± 0.028 | 0.392 ± 0.008 | 0.536 ± 0.006 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 224.8 | 31.2 | 365.6 | 376.4 |
| small ResNet + ECA, mean pool | 217.4 | 38.6 | 338.0 | 404.0 |
