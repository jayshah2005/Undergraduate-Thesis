# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.638 ± 0.011 | 0.556 ± 0.024 | 0.782 ± 0.012 | 0.818 ± 0.003 | 0.662 ± 0.016 |
| small ResNet + ECA, mean pool | 0.636 ± 0.008 | 0.554 ± 0.023 | 0.782 ± 0.031 | 0.818 ± 0.016 | 0.660 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 354.4 | 282.6 | 78.8 | 282.2 |
| small ResNet + ECA, mean pool | 352.6 | 284.4 | 78.6 | 282.4 |
