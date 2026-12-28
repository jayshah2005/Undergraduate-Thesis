# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.603 ± 0.016 | 0.849 ± 0.028 | 0.518 ± 0.029 | 0.378 ± 0.008 | 0.523 ± 0.007 |
| small ResNet + ECA, mean pool | 0.607 ± 0.023 | 0.855 ± 0.011 | 0.521 ± 0.032 | 0.382 ± 0.014 | 0.528 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 217.4 | 38.6 | 357.8 | 384.2 |
| small ResNet + ECA, mean pool | 219.0 | 37.0 | 355.6 | 386.4 |
