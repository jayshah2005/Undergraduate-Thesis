# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.633 ± 0.019 | 0.787 ± 0.041 | 0.580 ± 0.017 | 0.393 ± 0.018 | 0.524 ± 0.024 |
| small ResNet + CBAM, mean pool | 0.652 ± 0.023 | 0.784 ± 0.047 | 0.606 ± 0.037 | 0.408 ± 0.018 | 0.536 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 201.4 | 54.6 | 311.6 | 430.4 |
| small ResNet + CBAM, mean pool | 200.6 | 55.4 | 292.0 | 450.0 |
