# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.624 ± 0.006 | 0.531 ± 0.016 | 0.788 ± 0.012 | 0.816 ± 0.004 | 0.643 ± 0.011 |
| small ResNet, mean pool | 0.639 ± 0.015 | 0.562 ± 0.028 | 0.777 ± 0.031 | 0.817 ± 0.018 | 0.665 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 338.0 | 299.0 | 76.4 | 284.6 |
| small ResNet, mean pool | 357.8 | 279.2 | 80.6 | 280.4 |
