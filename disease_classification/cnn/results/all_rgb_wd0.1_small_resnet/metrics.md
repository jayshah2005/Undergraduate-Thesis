# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.639 ± 0.019 | 0.577 ± 0.038 | 0.750 ± 0.036 | 0.803 ± 0.018 | 0.671 ± 0.025 |
| small ResNet, mean pool | 0.632 ± 0.017 | 0.579 ± 0.045 | 0.726 ± 0.032 | 0.789 ± 0.008 | 0.667 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 367.6 | 269.4 | 90.4 | 270.6 |
| small ResNet, mean pool | 368.6 | 268.4 | 98.8 | 262.2 |
