# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.612 ± 0.022 | 0.862 ± 0.044 | 0.526 ± 0.041 | 0.386 ± 0.012 | 0.533 ± 0.011 |
| small ResNet + CBAM, mean pool | 0.614 ± 0.010 | 0.851 ± 0.019 | 0.532 ± 0.018 | 0.386 ± 0.006 | 0.531 ± 0.007 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 220.6 | 35.4 | 351.6 | 390.4 |
| small ResNet + CBAM, mean pool | 217.8 | 38.2 | 347.0 | 395.0 |
