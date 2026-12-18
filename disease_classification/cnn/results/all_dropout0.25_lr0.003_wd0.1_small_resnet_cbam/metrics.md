# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.661 ± 0.014 | 0.621 ± 0.026 | 0.731 ± 0.024 | 0.803 ± 0.012 | 0.700 ± 0.017 |
| small ResNet + CBAM, mean pool | 0.659 ± 0.006 | 0.614 ± 0.019 | 0.737 ± 0.033 | 0.805 ± 0.015 | 0.697 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 395.4 | 241.6 | 97.2 | 263.8 |
| small ResNet + CBAM, mean pool | 391.2 | 245.8 | 94.8 | 266.2 |
