# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.636 ± 0.015 | 0.575 ± 0.027 | 0.743 ± 0.011 | 0.798 ± 0.006 | 0.668 ± 0.020 |
| small ResNet + CBAM, mean pool | 0.638 ± 0.013 | 0.582 ± 0.031 | 0.739 ± 0.024 | 0.797 ± 0.008 | 0.672 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 366.2 | 270.8 | 92.8 | 268.2 |
| small ResNet + CBAM, mean pool | 370.6 | 266.4 | 94.4 | 266.6 |
