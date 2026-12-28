# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.637 ± 0.014 | 0.579 ± 0.038 | 0.740 ± 0.047 | 0.798 ± 0.021 | 0.671 ± 0.021 |
| small ResNet + ECA, mean pool | 0.636 ± 0.013 | 0.570 ± 0.026 | 0.753 ± 0.025 | 0.803 ± 0.013 | 0.667 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 369.0 | 268.0 | 93.8 | 267.2 |
| small ResNet + ECA, mean pool | 363.2 | 273.8 | 89.0 | 272.0 |
