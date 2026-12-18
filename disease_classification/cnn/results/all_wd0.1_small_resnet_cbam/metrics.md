# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.661 ± 0.022 | 0.639 ± 0.064 | 0.700 ± 0.054 | 0.791 ± 0.013 | 0.705 ± 0.034 |
| small ResNet + CBAM, mean pool | 0.665 ± 0.015 | 0.621 ± 0.032 | 0.742 ± 0.036 | 0.810 ± 0.016 | 0.703 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 406.8 | 230.2 | 108.2 | 252.8 |
| small ResNet + CBAM, mean pool | 395.8 | 241.2 | 93.2 | 267.8 |
