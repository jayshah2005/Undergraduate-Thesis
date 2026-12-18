# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.660 ± 0.018 | 0.644 ± 0.043 | 0.688 ± 0.034 | 0.785 ± 0.010 | 0.707 ± 0.025 |
| small ResNet, mean pool | 0.629 ± 0.011 | 0.560 ± 0.039 | 0.752 ± 0.044 | 0.801 ± 0.019 | 0.658 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 410.2 | 226.8 | 112.6 | 248.4 |
| small ResNet, mean pool | 356.6 | 280.4 | 89.4 | 271.6 |
