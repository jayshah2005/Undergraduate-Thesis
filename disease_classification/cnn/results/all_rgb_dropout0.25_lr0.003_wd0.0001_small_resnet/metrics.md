# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.645 ± 0.019 | 0.608 ± 0.043 | 0.709 ± 0.034 | 0.787 ± 0.012 | 0.685 ± 0.026 |
| small ResNet, mean pool | 0.633 ± 0.015 | 0.578 ± 0.037 | 0.730 ± 0.027 | 0.791 ± 0.007 | 0.667 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 387.6 | 249.4 | 105.2 | 255.8 |
| small ResNet, mean pool | 368.2 | 268.8 | 97.4 | 263.6 |
