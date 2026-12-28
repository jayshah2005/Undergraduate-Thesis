# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.609 ± 0.019 | 0.816 ± 0.062 | 0.538 ± 0.047 | 0.379 ± 0.007 | 0.517 ± 0.008 |
| small ResNet, mean pool | 0.607 ± 0.028 | 0.841 ± 0.015 | 0.526 ± 0.042 | 0.381 ± 0.019 | 0.524 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 208.8 | 47.2 | 342.8 | 399.2 |
| small ResNet, mean pool | 215.4 | 40.6 | 351.6 | 390.4 |
