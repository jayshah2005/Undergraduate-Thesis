# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.642 ± 0.014 | 0.791 ± 0.062 | 0.590 ± 0.034 | 0.400 ± 0.010 | 0.531 ± 0.018 |
| small ResNet + CBAM, mean pool | 0.651 ± 0.017 | 0.773 ± 0.054 | 0.609 ± 0.037 | 0.406 ± 0.011 | 0.531 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 202.6 | 53.4 | 304.2 | 437.8 |
| small ResNet + CBAM, mean pool | 197.8 | 58.2 | 290.2 | 451.8 |
