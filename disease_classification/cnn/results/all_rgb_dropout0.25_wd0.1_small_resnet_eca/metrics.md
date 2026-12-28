# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.645 ± 0.017 | 0.584 ± 0.051 | 0.751 ± 0.048 | 0.807 ± 0.018 | 0.676 ± 0.030 |
| small ResNet + ECA, mean pool | 0.647 ± 0.017 | 0.592 ± 0.030 | 0.745 ± 0.021 | 0.803 ± 0.012 | 0.681 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 372.2 | 264.8 | 89.8 | 271.2 |
| small ResNet + ECA, mean pool | 376.8 | 260.2 | 92.2 | 268.8 |
