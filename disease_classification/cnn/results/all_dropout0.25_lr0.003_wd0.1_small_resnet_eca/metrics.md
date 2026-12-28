# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.657 ± 0.018 | 0.617 ± 0.055 | 0.728 ± 0.052 | 0.801 ± 0.017 | 0.695 ± 0.029 |
| small ResNet + ECA, mean pool | 0.652 ± 0.013 | 0.608 ± 0.024 | 0.730 ± 0.027 | 0.799 ± 0.014 | 0.691 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 392.8 | 244.2 | 98.2 | 262.8 |
| small ResNet + ECA, mean pool | 387.6 | 249.4 | 97.6 | 263.4 |
