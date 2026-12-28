# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.591 ± 0.017 | 0.855 ± 0.044 | 0.500 ± 0.032 | 0.371 ± 0.010 | 0.517 ± 0.014 |
| small ResNet + ECA, mean pool | 0.593 ± 0.020 | 0.866 ± 0.021 | 0.499 ± 0.030 | 0.374 ± 0.011 | 0.522 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 218.8 | 37.2 | 370.8 | 371.2 |
| small ResNet + ECA, mean pool | 221.6 | 34.4 | 372.0 | 370.0 |
