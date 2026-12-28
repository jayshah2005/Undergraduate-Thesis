# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.617 ± 0.016 | 0.863 ± 0.016 | 0.533 ± 0.018 | 0.389 ± 0.012 | 0.536 ± 0.013 |
| small ResNet + CBAM, mean pool | 0.620 ± 0.019 | 0.855 ± 0.027 | 0.539 ± 0.032 | 0.391 ± 0.011 | 0.536 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 220.8 | 35.2 | 346.6 | 395.4 |
| small ResNet + CBAM, mean pool | 219.0 | 37.0 | 342.0 | 400.0 |
