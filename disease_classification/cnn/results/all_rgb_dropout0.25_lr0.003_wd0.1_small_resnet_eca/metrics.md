# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.640 ± 0.011 | 0.591 ± 0.028 | 0.726 ± 0.027 | 0.792 ± 0.011 | 0.676 ± 0.017 |
| small ResNet + ECA, mean pool | 0.634 ± 0.020 | 0.564 ± 0.026 | 0.757 ± 0.025 | 0.804 ± 0.019 | 0.663 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 376.2 | 260.8 | 98.8 | 262.2 |
| small ResNet + ECA, mean pool | 359.4 | 277.6 | 87.8 | 273.2 |
