# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.660 ± 0.024 | 0.650 ± 0.058 | 0.678 ± 0.044 | 0.781 ± 0.012 | 0.708 ± 0.033 |
| small ResNet + ECA, mean pool | 0.665 ± 0.014 | 0.620 ± 0.031 | 0.743 ± 0.041 | 0.811 ± 0.021 | 0.702 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 414.0 | 223.0 | 116.4 | 244.6 |
| small ResNet + ECA, mean pool | 395.2 | 241.8 | 92.6 | 268.4 |
