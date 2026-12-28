# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.634 ± 0.008 | 0.562 ± 0.033 | 0.761 ± 0.038 | 0.807 ± 0.016 | 0.662 ± 0.018 |
| small ResNet + ECA, mean pool | 0.640 ± 0.017 | 0.583 ± 0.023 | 0.742 ± 0.024 | 0.799 ± 0.016 | 0.674 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 358.0 | 279.0 | 86.4 | 274.6 |
| small ResNet + ECA, mean pool | 371.4 | 265.6 | 93.2 | 267.8 |
