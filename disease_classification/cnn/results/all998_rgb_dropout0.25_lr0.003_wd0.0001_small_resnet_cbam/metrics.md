# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.620 ± 0.011 | 0.856 ± 0.028 | 0.538 ± 0.022 | 0.390 ± 0.006 | 0.536 ± 0.006 |
| small ResNet + CBAM, mean pool | 0.614 ± 0.010 | 0.848 ± 0.022 | 0.534 ± 0.019 | 0.386 ± 0.005 | 0.530 ± 0.005 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 219.2 | 36.8 | 342.8 | 399.2 |
| small ResNet + CBAM, mean pool | 217.0 | 39.0 | 346.0 | 396.0 |
