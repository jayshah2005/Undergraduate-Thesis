# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.625 ± 0.022 | 0.561 ± 0.047 | 0.739 ± 0.044 | 0.792 ± 0.022 | 0.655 ± 0.032 |
| small ResNet, mean pool | 0.631 ± 0.003 | 0.572 ± 0.028 | 0.736 ± 0.049 | 0.794 ± 0.021 | 0.664 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 357.2 | 279.8 | 94.4 | 266.6 |
| small ResNet, mean pool | 364.2 | 272.8 | 95.4 | 265.6 |
