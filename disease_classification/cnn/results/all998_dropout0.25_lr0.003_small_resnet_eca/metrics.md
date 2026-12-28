# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.627 ± 0.026 | 0.827 ± 0.048 | 0.558 ± 0.043 | 0.393 ± 0.019 | 0.532 ± 0.020 |
| small ResNet + ECA, mean pool | 0.632 ± 0.020 | 0.743 ± 0.040 | 0.593 ± 0.033 | 0.387 ± 0.015 | 0.509 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 211.6 | 44.4 | 328.0 | 414.0 |
| small ResNet + ECA, mean pool | 190.2 | 65.8 | 301.8 | 440.2 |
