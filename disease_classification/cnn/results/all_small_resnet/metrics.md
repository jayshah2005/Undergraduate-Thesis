# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.638 ± 0.023 | 0.574 ± 0.043 | 0.751 ± 0.035 | 0.803 ± 0.017 | 0.668 ± 0.029 |
| small ResNet, mean pool | 0.663 ± 0.015 | 0.614 ± 0.034 | 0.750 ± 0.030 | 0.813 ± 0.013 | 0.699 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 365.4 | 271.6 | 89.8 | 271.2 |
| small ResNet, mean pool | 390.8 | 246.2 | 90.4 | 270.6 |
