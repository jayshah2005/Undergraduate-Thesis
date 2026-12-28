# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.636 ± 0.014 | 0.558 ± 0.029 | 0.773 ± 0.022 | 0.813 ± 0.011 | 0.661 ± 0.020 |
| small ResNet, mean pool | 0.627 ± 0.014 | 0.561 ± 0.025 | 0.745 ± 0.039 | 0.796 ± 0.022 | 0.658 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 355.4 | 281.6 | 82.0 | 279.0 |
| small ResNet, mean pool | 357.4 | 279.6 | 92.2 | 268.8 |
