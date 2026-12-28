# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.636 ± 0.016 | 0.828 ± 0.047 | 0.570 ± 0.031 | 0.400 ± 0.011 | 0.539 ± 0.015 |
| small ResNet + ECA, mean pool | 0.655 ± 0.021 | 0.759 ± 0.057 | 0.619 ± 0.042 | 0.408 ± 0.016 | 0.530 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 212.0 | 44.0 | 318.8 | 423.2 |
| small ResNet + ECA, mean pool | 194.4 | 61.6 | 282.4 | 459.6 |
