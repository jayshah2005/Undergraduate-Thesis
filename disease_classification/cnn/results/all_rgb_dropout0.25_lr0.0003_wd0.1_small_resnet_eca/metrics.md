# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.647 ± 0.008 | 0.584 ± 0.013 | 0.758 ± 0.014 | 0.810 ± 0.009 | 0.679 ± 0.009 |
| small ResNet + ECA, mean pool | 0.647 ± 0.017 | 0.579 ± 0.033 | 0.766 ± 0.019 | 0.814 ± 0.009 | 0.676 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 372.0 | 265.0 | 87.4 | 273.6 |
| small ResNet + ECA, mean pool | 369.0 | 268.0 | 84.6 | 276.4 |
