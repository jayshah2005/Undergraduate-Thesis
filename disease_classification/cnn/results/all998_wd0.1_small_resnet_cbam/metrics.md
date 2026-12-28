# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.640 ± 0.020 | 0.760 ± 0.076 | 0.599 ± 0.033 | 0.395 ± 0.020 | 0.520 ± 0.032 |
| small ResNet + CBAM, mean pool | 0.639 ± 0.024 | 0.809 ± 0.064 | 0.580 ± 0.046 | 0.400 ± 0.017 | 0.534 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 194.6 | 61.4 | 297.4 | 444.6 |
| small ResNet + CBAM, mean pool | 207.0 | 49.0 | 311.6 | 430.4 |
