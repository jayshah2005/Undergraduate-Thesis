# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.647 ± 0.033 | 0.584 ± 0.068 | 0.757 ± 0.034 | 0.810 ± 0.010 | 0.677 ± 0.048 |
| small ResNet + ECA, mean pool | 0.653 ± 0.009 | 0.584 ± 0.021 | 0.775 ± 0.014 | 0.821 ± 0.004 | 0.682 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 372.0 | 265.0 | 87.6 | 273.4 |
| small ResNet + ECA, mean pool | 372.2 | 264.8 | 81.4 | 279.6 |
