# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.638 ± 0.012 | 0.557 ± 0.028 | 0.781 ± 0.024 | 0.818 ± 0.011 | 0.662 ± 0.018 |
| small ResNet, mean pool | 0.634 ± 0.014 | 0.558 ± 0.026 | 0.768 ± 0.016 | 0.809 ± 0.009 | 0.660 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 355.0 | 282.0 | 79.2 | 281.8 |
| small ResNet, mean pool | 355.4 | 281.6 | 83.8 | 277.2 |
