# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.640 ± 0.007 | 0.568 ± 0.030 | 0.767 ± 0.038 | 0.813 ± 0.017 | 0.668 ± 0.015 |
| small ResNet + ECA, mean pool | 0.637 ± 0.014 | 0.575 ± 0.033 | 0.747 ± 0.032 | 0.801 ± 0.014 | 0.669 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 362.0 | 275.0 | 84.0 | 277.0 |
| small ResNet + ECA, mean pool | 366.0 | 271.0 | 91.2 | 269.8 |
