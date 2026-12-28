# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.640 ± 0.014 | 0.561 ± 0.041 | 0.781 ± 0.044 | 0.820 ± 0.021 | 0.665 ± 0.024 |
| small ResNet + ECA, mean pool | 0.652 ± 0.014 | 0.591 ± 0.025 | 0.758 ± 0.007 | 0.812 ± 0.006 | 0.684 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 357.2 | 279.8 | 79.2 | 281.8 |
| small ResNet + ECA, mean pool | 376.6 | 260.4 | 87.4 | 273.6 |
