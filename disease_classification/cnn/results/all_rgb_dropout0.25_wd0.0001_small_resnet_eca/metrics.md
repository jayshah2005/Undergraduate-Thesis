# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.646 ± 0.010 | 0.585 ± 0.033 | 0.755 ± 0.041 | 0.809 ± 0.019 | 0.678 ± 0.018 |
| small ResNet + ECA, mean pool | 0.639 ± 0.022 | 0.576 ± 0.037 | 0.752 ± 0.027 | 0.804 ± 0.016 | 0.670 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 372.6 | 264.4 | 88.6 | 272.4 |
| small ResNet + ECA, mean pool | 366.6 | 270.4 | 89.6 | 271.4 |
