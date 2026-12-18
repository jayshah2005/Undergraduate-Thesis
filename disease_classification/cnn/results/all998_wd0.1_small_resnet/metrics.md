# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.638 ± 0.021 | 0.782 ± 0.102 | 0.588 ± 0.062 | 0.396 ± 0.009 | 0.524 ± 0.022 |
| small ResNet, mean pool | 0.648 ± 0.020 | 0.749 ± 0.049 | 0.613 ± 0.037 | 0.401 ± 0.016 | 0.522 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 200.2 | 55.8 | 305.8 | 436.2 |
| small ResNet, mean pool | 191.8 | 64.2 | 286.8 | 455.2 |
