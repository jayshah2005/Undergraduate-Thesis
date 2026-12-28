# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.635 ± 0.022 | 0.586 ± 0.052 | 0.721 ± 0.034 | 0.788 ± 0.009 | 0.671 ± 0.033 |
| small ResNet, mean pool | 0.631 ± 0.014 | 0.571 ± 0.041 | 0.738 ± 0.036 | 0.794 ± 0.011 | 0.664 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 373.6 | 263.4 | 100.6 | 260.4 |
| small ResNet, mean pool | 363.8 | 273.2 | 94.6 | 266.4 |
