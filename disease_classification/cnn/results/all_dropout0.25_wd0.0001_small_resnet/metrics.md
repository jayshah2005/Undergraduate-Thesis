# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.659 ± 0.013 | 0.633 ± 0.026 | 0.705 ± 0.049 | 0.792 ± 0.024 | 0.703 ± 0.013 |
| small ResNet, mean pool | 0.661 ± 0.022 | 0.630 ± 0.060 | 0.717 ± 0.046 | 0.798 ± 0.012 | 0.702 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 403.0 | 234.0 | 106.4 | 254.6 |
| small ResNet, mean pool | 401.2 | 235.8 | 102.2 | 258.8 |
