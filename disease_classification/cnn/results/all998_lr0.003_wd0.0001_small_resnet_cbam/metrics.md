# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.634 ± 0.015 | 0.799 ± 0.030 | 0.577 ± 0.019 | 0.395 ± 0.013 | 0.528 ± 0.016 |
| small ResNet + CBAM, mean pool | 0.640 ± 0.018 | 0.800 ± 0.039 | 0.585 ± 0.034 | 0.400 ± 0.012 | 0.533 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 204.6 | 51.4 | 314.0 | 428.0 |
| small ResNet + CBAM, mean pool | 204.8 | 51.2 | 307.6 | 434.4 |
