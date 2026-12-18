# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.658 ± 0.021 | 0.621 ± 0.057 | 0.723 ± 0.050 | 0.800 ± 0.018 | 0.698 ± 0.033 |
| small ResNet, mean pool | 0.663 ± 0.008 | 0.638 ± 0.019 | 0.707 ± 0.024 | 0.794 ± 0.010 | 0.707 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 395.8 | 241.2 | 100.0 | 261.0 |
| small ResNet, mean pool | 406.2 | 230.8 | 105.8 | 255.2 |
