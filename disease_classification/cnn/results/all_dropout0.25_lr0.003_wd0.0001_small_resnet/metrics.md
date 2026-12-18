# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.655 ± 0.017 | 0.594 ± 0.033 | 0.762 ± 0.026 | 0.815 ± 0.013 | 0.687 ± 0.022 |
| small ResNet, mean pool | 0.630 ± 0.023 | 0.557 ± 0.061 | 0.760 ± 0.058 | 0.806 ± 0.027 | 0.657 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 378.4 | 258.6 | 86.0 | 275.0 |
| small ResNet, mean pool | 355.0 | 282.0 | 86.8 | 274.2 |
