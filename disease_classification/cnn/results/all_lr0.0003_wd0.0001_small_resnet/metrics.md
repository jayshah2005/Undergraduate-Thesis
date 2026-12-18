# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.652 ± 0.017 | 0.594 ± 0.048 | 0.754 ± 0.050 | 0.811 ± 0.022 | 0.685 ± 0.027 |
| small ResNet, mean pool | 0.651 ± 0.015 | 0.594 ± 0.032 | 0.751 ± 0.028 | 0.809 ± 0.012 | 0.684 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 378.6 | 258.4 | 88.8 | 272.2 |
| small ResNet, mean pool | 378.4 | 258.6 | 89.8 | 271.2 |
