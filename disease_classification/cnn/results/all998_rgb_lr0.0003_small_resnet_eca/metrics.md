# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.604 ± 0.007 | 0.873 ± 0.027 | 0.511 ± 0.013 | 0.381 ± 0.006 | 0.530 ± 0.010 |
| small ResNet + ECA, mean pool | 0.606 ± 0.017 | 0.863 ± 0.013 | 0.518 ± 0.023 | 0.382 ± 0.011 | 0.530 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 223.4 | 32.6 | 362.8 | 379.2 |
| small ResNet + ECA, mean pool | 221.0 | 35.0 | 357.8 | 384.2 |
