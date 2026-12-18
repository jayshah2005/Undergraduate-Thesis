# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.652 ± 0.018 | 0.625 ± 0.044 | 0.698 ± 0.045 | 0.786 ± 0.018 | 0.695 ± 0.026 |
| small ResNet + CBAM, mean pool | 0.663 ± 0.011 | 0.613 ± 0.032 | 0.751 ± 0.053 | 0.814 ± 0.025 | 0.699 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 398.4 | 238.6 | 109.2 | 251.8 |
| small ResNet + CBAM, mean pool | 390.6 | 246.4 | 90.0 | 271.0 |
