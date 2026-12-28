# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.651 ± 0.024 | 0.824 ± 0.042 | 0.591 ± 0.039 | 0.411 ± 0.018 | 0.548 ± 0.018 |
| small ResNet + ECA, mean pool | 0.639 ± 0.024 | 0.827 ± 0.037 | 0.575 ± 0.037 | 0.402 ± 0.017 | 0.541 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 211.0 | 45.0 | 303.4 | 438.6 |
| small ResNet + ECA, mean pool | 211.6 | 44.4 | 315.6 | 426.4 |
