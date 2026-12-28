# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.632 ± 0.008 | 0.567 ± 0.038 | 0.747 ± 0.054 | 0.800 ± 0.024 | 0.662 ± 0.019 |
| small ResNet, mean pool | 0.630 ± 0.026 | 0.569 ± 0.062 | 0.736 ± 0.040 | 0.793 ± 0.009 | 0.661 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 361.0 | 276.0 | 91.2 | 269.8 |
| small ResNet, mean pool | 362.6 | 274.4 | 95.2 | 265.8 |
