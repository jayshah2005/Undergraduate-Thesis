# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.636 ± 0.032 | 0.849 ± 0.020 | 0.563 ± 0.039 | 0.402 ± 0.024 | 0.545 ± 0.025 |
| small ResNet + ECA, mean pool | 0.646 ± 0.017 | 0.775 ± 0.066 | 0.601 ± 0.014 | 0.401 ± 0.020 | 0.528 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 217.4 | 38.6 | 324.6 | 417.4 |
| small ResNet + ECA, mean pool | 198.4 | 57.6 | 296.0 | 446.0 |
