# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.655 ± 0.024 | 0.808 ± 0.059 | 0.602 ± 0.038 | 0.412 ± 0.021 | 0.545 ± 0.026 |
| small ResNet + CBAM, mean pool | 0.638 ± 0.034 | 0.770 ± 0.059 | 0.592 ± 0.063 | 0.396 ± 0.025 | 0.522 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 206.8 | 49.2 | 295.4 | 446.6 |
| small ResNet + CBAM, mean pool | 197.0 | 59.0 | 302.6 | 439.4 |
