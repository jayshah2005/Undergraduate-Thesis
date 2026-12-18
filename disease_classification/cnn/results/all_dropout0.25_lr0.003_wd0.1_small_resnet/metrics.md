# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.662 ± 0.013 | 0.630 ± 0.036 | 0.716 ± 0.044 | 0.798 ± 0.017 | 0.704 ± 0.019 |
| small ResNet, mean pool | 0.634 ± 0.024 | 0.581 ± 0.066 | 0.729 ± 0.066 | 0.793 ± 0.026 | 0.668 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 401.6 | 235.4 | 102.4 | 258.6 |
| small ResNet, mean pool | 369.8 | 267.2 | 97.8 | 263.2 |
