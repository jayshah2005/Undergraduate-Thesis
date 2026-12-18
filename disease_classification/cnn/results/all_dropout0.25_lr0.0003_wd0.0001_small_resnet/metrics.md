# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.644 ± 0.009 | 0.579 ± 0.041 | 0.759 ± 0.050 | 0.811 ± 0.020 | 0.674 ± 0.021 |
| small ResNet, mean pool | 0.661 ± 0.016 | 0.628 ± 0.061 | 0.718 ± 0.071 | 0.800 ± 0.027 | 0.701 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 368.8 | 268.2 | 87.0 | 274.0 |
| small ResNet, mean pool | 400.2 | 236.8 | 101.8 | 259.2 |
