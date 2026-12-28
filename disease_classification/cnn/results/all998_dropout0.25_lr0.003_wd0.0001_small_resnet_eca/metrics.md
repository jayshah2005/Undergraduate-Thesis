# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.625 ± 0.029 | 0.798 ± 0.065 | 0.565 ± 0.058 | 0.389 ± 0.015 | 0.522 ± 0.012 |
| small ResNet + ECA, mean pool | 0.637 ± 0.018 | 0.770 ± 0.031 | 0.591 ± 0.022 | 0.394 ± 0.017 | 0.521 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 204.2 | 51.8 | 322.6 | 419.4 |
| small ResNet + ECA, mean pool | 197.2 | 58.8 | 303.8 | 438.2 |
