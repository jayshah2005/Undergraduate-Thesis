# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.640 ± 0.011 | 0.567 ± 0.044 | 0.770 ± 0.047 | 0.814 ± 0.019 | 0.667 ± 0.024 |
| small ResNet, mean pool | 0.635 ± 0.018 | 0.551 ± 0.025 | 0.784 ± 0.028 | 0.819 ± 0.020 | 0.658 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 361.2 | 275.8 | 83.2 | 277.8 |
| small ResNet, mean pool | 351.0 | 286.0 | 77.8 | 283.2 |
