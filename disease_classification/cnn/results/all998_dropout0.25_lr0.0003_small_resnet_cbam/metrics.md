# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.638 ± 0.031 | 0.835 ± 0.045 | 0.570 ± 0.033 | 0.402 ± 0.026 | 0.542 ± 0.032 |
| small ResNet + CBAM, mean pool | 0.643 ± 0.020 | 0.782 ± 0.014 | 0.596 ± 0.026 | 0.401 ± 0.016 | 0.530 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 213.8 | 42.2 | 319.2 | 422.8 |
| small ResNet + CBAM, mean pool | 200.2 | 55.8 | 300.0 | 442.0 |
