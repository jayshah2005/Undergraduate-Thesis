# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.641 ± 0.010 | 0.564 ± 0.024 | 0.778 ± 0.021 | 0.818 ± 0.009 | 0.667 ± 0.015 |
| small ResNet + ECA, mean pool | 0.645 ± 0.015 | 0.578 ± 0.048 | 0.762 ± 0.049 | 0.812 ± 0.022 | 0.674 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 359.2 | 277.8 | 80.0 | 281.0 |
| small ResNet + ECA, mean pool | 368.4 | 268.6 | 86.0 | 275.0 |
