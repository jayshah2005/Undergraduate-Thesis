# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.637 ± 0.027 | 0.561 ± 0.056 | 0.772 ± 0.029 | 0.813 ± 0.010 | 0.663 ± 0.038 |
| small ResNet + ECA, mean pool | 0.658 ± 0.012 | 0.611 ± 0.052 | 0.741 ± 0.067 | 0.809 ± 0.026 | 0.695 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 357.4 | 279.6 | 82.2 | 278.8 |
| small ResNet + ECA, mean pool | 389.4 | 247.6 | 93.4 | 267.6 |
