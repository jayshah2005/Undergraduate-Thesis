# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.650 ± 0.030 | 0.827 ± 0.051 | 0.589 ± 0.033 | 0.410 ± 0.027 | 0.548 ± 0.032 |
| small ResNet + CBAM, mean pool | 0.640 ± 0.028 | 0.805 ± 0.047 | 0.583 ± 0.045 | 0.401 ± 0.022 | 0.534 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 211.6 | 44.4 | 304.6 | 437.4 |
| small ResNet + CBAM, mean pool | 206.0 | 50.0 | 309.4 | 432.6 |
