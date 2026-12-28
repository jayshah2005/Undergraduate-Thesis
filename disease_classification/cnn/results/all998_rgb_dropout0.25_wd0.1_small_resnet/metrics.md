# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.593 ± 0.016 | 0.874 ± 0.012 | 0.496 ± 0.024 | 0.375 ± 0.009 | 0.524 ± 0.008 |
| small ResNet, mean pool | 0.595 ± 0.015 | 0.864 ± 0.028 | 0.502 ± 0.026 | 0.375 ± 0.008 | 0.523 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 223.8 | 32.2 | 373.8 | 368.2 |
| small ResNet, mean pool | 221.2 | 34.8 | 369.4 | 372.6 |
