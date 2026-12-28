# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.634 ± 0.007 | 0.561 ± 0.031 | 0.763 ± 0.039 | 0.808 ± 0.018 | 0.661 ± 0.017 |
| small ResNet + ECA, mean pool | 0.635 ± 0.010 | 0.563 ± 0.014 | 0.763 ± 0.018 | 0.807 ± 0.012 | 0.663 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 357.2 | 279.8 | 85.4 | 275.6 |
| small ResNet + ECA, mean pool | 358.6 | 278.4 | 85.6 | 275.4 |
