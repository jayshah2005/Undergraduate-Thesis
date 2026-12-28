# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.651 ± 0.023 | 0.600 ± 0.062 | 0.742 ± 0.052 | 0.805 ± 0.019 | 0.685 ± 0.038 |
| small ResNet + ECA, mean pool | 0.652 ± 0.007 | 0.605 ± 0.018 | 0.736 ± 0.022 | 0.802 ± 0.009 | 0.689 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 382.0 | 255.0 | 93.2 | 267.8 |
| small ResNet + ECA, mean pool | 385.2 | 251.8 | 95.4 | 265.6 |
