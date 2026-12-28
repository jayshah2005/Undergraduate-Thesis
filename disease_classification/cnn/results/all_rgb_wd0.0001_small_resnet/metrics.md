# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.635 ± 0.021 | 0.565 ± 0.040 | 0.759 ± 0.046 | 0.806 ± 0.026 | 0.663 ± 0.027 |
| small ResNet, mean pool | 0.638 ± 0.014 | 0.575 ± 0.045 | 0.748 ± 0.051 | 0.803 ± 0.021 | 0.669 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 359.6 | 277.4 | 87.0 | 274.0 |
| small ResNet, mean pool | 366.4 | 270.6 | 91.0 | 270.0 |
