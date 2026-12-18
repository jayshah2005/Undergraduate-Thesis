# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.643 ± 0.011 | 0.577 ± 0.040 | 0.758 ± 0.046 | 0.810 ± 0.021 | 0.673 ± 0.022 |
| small ResNet, mean pool | 0.654 ± 0.006 | 0.610 ± 0.020 | 0.732 ± 0.032 | 0.801 ± 0.015 | 0.693 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 367.6 | 269.4 | 87.2 | 273.8 |
| small ResNet, mean pool | 388.8 | 248.2 | 96.8 | 264.2 |
