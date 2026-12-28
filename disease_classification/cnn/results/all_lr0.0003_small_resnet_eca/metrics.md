# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.656 ± 0.019 | 0.602 ± 0.049 | 0.750 ± 0.044 | 0.810 ± 0.018 | 0.690 ± 0.028 |
| small ResNet + ECA, mean pool | 0.668 ± 0.024 | 0.636 ± 0.051 | 0.724 ± 0.035 | 0.803 ± 0.014 | 0.709 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 383.6 | 253.4 | 90.4 | 270.6 |
| small ResNet + ECA, mean pool | 405.2 | 231.8 | 99.6 | 261.4 |
