# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.631 ± 0.017 | 0.546 ± 0.033 | 0.782 ± 0.023 | 0.816 ± 0.012 | 0.654 ± 0.023 |
| small ResNet, mean pool | 0.636 ± 0.018 | 0.552 ± 0.032 | 0.784 ± 0.021 | 0.819 ± 0.013 | 0.659 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 347.8 | 289.2 | 78.6 | 282.4 |
| small ResNet, mean pool | 351.6 | 285.4 | 77.8 | 283.2 |
