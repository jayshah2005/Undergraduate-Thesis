# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.640 ± 0.014 | 0.596 ± 0.022 | 0.718 ± 0.041 | 0.789 ± 0.021 | 0.678 ± 0.014 |
| small ResNet, mean pool | 0.642 ± 0.013 | 0.586 ± 0.025 | 0.742 ± 0.017 | 0.800 ± 0.008 | 0.676 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 379.4 | 257.6 | 101.8 | 259.2 |
| small ResNet, mean pool | 373.2 | 263.8 | 93.2 | 267.8 |
