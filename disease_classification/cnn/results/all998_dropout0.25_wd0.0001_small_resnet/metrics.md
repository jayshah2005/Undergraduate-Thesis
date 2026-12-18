# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.646 ± 0.012 | 0.814 ± 0.090 | 0.588 ± 0.032 | 0.405 ± 0.015 | 0.540 ± 0.032 |
| small ResNet, mean pool | 0.657 ± 0.026 | 0.727 ± 0.051 | 0.633 ± 0.049 | 0.407 ± 0.018 | 0.521 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 208.4 | 47.6 | 306.0 | 436.0 |
| small ResNet, mean pool | 186.0 | 70.0 | 272.6 | 469.4 |
