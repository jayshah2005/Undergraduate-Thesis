# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.651 ± 0.015 | 0.822 ± 0.049 | 0.591 ± 0.017 | 0.410 ± 0.015 | 0.547 ± 0.023 |
| small ResNet + ECA, mean pool | 0.655 ± 0.015 | 0.795 ± 0.044 | 0.606 ± 0.033 | 0.411 ± 0.010 | 0.541 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 210.4 | 45.6 | 303.2 | 438.8 |
| small ResNet + ECA, mean pool | 203.4 | 52.6 | 292.2 | 449.8 |
