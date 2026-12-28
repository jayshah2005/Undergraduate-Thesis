# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.634 ± 0.009 | 0.563 ± 0.024 | 0.758 ± 0.034 | 0.805 ± 0.017 | 0.662 ± 0.013 |
| small ResNet, mean pool | 0.635 ± 0.015 | 0.565 ± 0.016 | 0.758 ± 0.026 | 0.805 ± 0.018 | 0.664 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 358.8 | 278.2 | 87.2 | 273.8 |
| small ResNet, mean pool | 359.8 | 277.2 | 87.4 | 273.6 |
