# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.641 ± 0.015 | 0.576 ± 0.037 | 0.755 ± 0.058 | 0.807 ± 0.029 | 0.672 ± 0.020 |
| small ResNet, mean pool | 0.630 ± 0.017 | 0.561 ± 0.042 | 0.752 ± 0.037 | 0.800 ± 0.015 | 0.658 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 367.2 | 269.8 | 88.6 | 272.4 |
| small ResNet, mean pool | 357.2 | 279.8 | 89.6 | 271.4 |
