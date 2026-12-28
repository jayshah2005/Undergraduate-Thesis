# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.632 ± 0.018 | 0.557 ± 0.038 | 0.765 ± 0.018 | 0.807 ± 0.004 | 0.658 ± 0.027 |
| small ResNet, mean pool | 0.631 ± 0.016 | 0.569 ± 0.038 | 0.740 ± 0.037 | 0.795 ± 0.015 | 0.663 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 354.8 | 282.2 | 85.0 | 276.0 |
| small ResNet, mean pool | 362.6 | 274.4 | 94.0 | 267.0 |
