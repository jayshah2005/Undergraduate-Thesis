# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.659 ± 0.013 | 0.766 ± 0.070 | 0.622 ± 0.033 | 0.412 ± 0.012 | 0.535 ± 0.022 |
| small ResNet + CBAM, mean pool | 0.646 ± 0.019 | 0.702 ± 0.066 | 0.627 ± 0.014 | 0.393 ± 0.025 | 0.503 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 196.2 | 59.8 | 280.2 | 461.8 |
| small ResNet + CBAM, mean pool | 179.6 | 76.4 | 277.0 | 465.0 |
