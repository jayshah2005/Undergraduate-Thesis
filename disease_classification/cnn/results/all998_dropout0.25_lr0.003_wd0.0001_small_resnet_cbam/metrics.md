# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.638 ± 0.015 | 0.786 ± 0.041 | 0.587 ± 0.030 | 0.397 ± 0.010 | 0.527 ± 0.011 |
| small ResNet + CBAM, mean pool | 0.636 ± 0.013 | 0.790 ± 0.059 | 0.583 ± 0.020 | 0.395 ± 0.014 | 0.526 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 201.2 | 54.8 | 306.4 | 435.6 |
| small ResNet + CBAM, mean pool | 202.2 | 53.8 | 309.6 | 432.4 |
