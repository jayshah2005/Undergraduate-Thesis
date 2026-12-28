# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.634 ± 0.013 | 0.581 ± 0.047 | 0.727 ± 0.054 | 0.792 ± 0.020 | 0.669 ± 0.026 |
| small ResNet, mean pool | 0.642 ± 0.006 | 0.586 ± 0.010 | 0.740 ± 0.013 | 0.799 ± 0.007 | 0.676 ± 0.007 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 370.4 | 266.6 | 98.4 | 262.6 |
| small ResNet, mean pool | 373.6 | 263.4 | 94.0 | 267.0 |
