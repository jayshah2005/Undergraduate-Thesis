# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.665 ± 0.013 | 0.643 ± 0.048 | 0.704 ± 0.054 | 0.794 ± 0.018 | 0.709 ± 0.023 |
| small ResNet + CBAM, mean pool | 0.657 ± 0.007 | 0.642 ± 0.032 | 0.681 ± 0.045 | 0.782 ± 0.017 | 0.704 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 409.4 | 227.6 | 107.0 | 254.0 |
| small ResNet + CBAM, mean pool | 409.2 | 227.8 | 115.0 | 246.0 |
