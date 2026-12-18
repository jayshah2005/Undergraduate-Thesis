# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.637 ± 0.012 | 0.565 ± 0.050 | 0.763 ± 0.064 | 0.811 ± 0.030 | 0.664 ± 0.027 |
| small ResNet, mean pool | 0.658 ± 0.008 | 0.614 ± 0.034 | 0.736 ± 0.049 | 0.805 ± 0.021 | 0.696 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 360.2 | 276.8 | 85.4 | 275.6 |
| small ResNet, mean pool | 391.2 | 245.8 | 95.4 | 265.6 |
