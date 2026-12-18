# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.669 ± 0.011 | 0.660 ± 0.037 | 0.684 ± 0.055 | 0.788 ± 0.022 | 0.717 ± 0.016 |
| small ResNet + CBAM, mean pool | 0.656 ± 0.020 | 0.614 ± 0.027 | 0.729 ± 0.015 | 0.800 ± 0.013 | 0.695 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 420.6 | 216.4 | 114.2 | 246.8 |
| small ResNet + CBAM, mean pool | 391.4 | 245.6 | 97.8 | 263.2 |
