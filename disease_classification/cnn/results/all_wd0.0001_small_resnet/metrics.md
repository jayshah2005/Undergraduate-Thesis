# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.615 ± 0.019 | 0.537 ± 0.051 | 0.754 ± 0.062 | 0.796 ± 0.030 | 0.639 ± 0.032 |
| small ResNet, mean pool | 0.669 ± 0.017 | 0.646 ± 0.047 | 0.709 ± 0.048 | 0.798 ± 0.018 | 0.713 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 342.0 | 295.0 | 88.8 | 272.2 |
| small ResNet, mean pool | 411.6 | 225.4 | 105.0 | 256.0 |
