# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.601 ± 0.010 | 0.850 ± 0.020 | 0.515 ± 0.020 | 0.377 ± 0.005 | 0.522 ± 0.004 |
| small ResNet, mean pool | 0.587 ± 0.024 | 0.855 ± 0.018 | 0.494 ± 0.036 | 0.369 ± 0.013 | 0.515 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 217.6 | 38.4 | 359.6 | 382.4 |
| small ResNet, mean pool | 218.8 | 37.2 | 375.4 | 366.6 |
