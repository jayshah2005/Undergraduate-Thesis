# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.647 ± 0.021 | 0.811 ± 0.062 | 0.590 ± 0.037 | 0.406 ± 0.018 | 0.541 ± 0.024 |
| small ResNet + CBAM, mean pool | 0.650 ± 0.023 | 0.777 ± 0.064 | 0.606 ± 0.043 | 0.406 ± 0.019 | 0.532 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 207.6 | 48.4 | 304.0 | 438.0 |
| small ResNet + CBAM, mean pool | 199.0 | 57.0 | 292.2 | 449.8 |
