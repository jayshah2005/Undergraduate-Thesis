# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.635 ± 0.007 | 0.549 ± 0.017 | 0.788 ± 0.017 | 0.821 ± 0.009 | 0.658 ± 0.011 |
| small ResNet, mean pool | 0.641 ± 0.019 | 0.573 ± 0.037 | 0.760 ± 0.020 | 0.808 ± 0.009 | 0.670 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 349.8 | 287.2 | 76.6 | 284.4 |
| small ResNet, mean pool | 365.2 | 271.8 | 86.8 | 274.2 |
