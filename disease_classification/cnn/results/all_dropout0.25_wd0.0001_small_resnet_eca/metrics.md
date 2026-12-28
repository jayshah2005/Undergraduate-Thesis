# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.656 ± 0.025 | 0.611 ± 0.074 | 0.735 ± 0.067 | 0.805 ± 0.023 | 0.691 ± 0.041 |
| small ResNet + ECA, mean pool | 0.657 ± 0.015 | 0.594 ± 0.041 | 0.768 ± 0.044 | 0.820 ± 0.020 | 0.688 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 389.0 | 248.0 | 95.8 | 265.2 |
| small ResNet + ECA, mean pool | 378.4 | 258.6 | 83.6 | 277.4 |
