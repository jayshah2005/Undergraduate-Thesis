# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.642 ± 0.018 | 0.600 ± 0.044 | 0.715 ± 0.037 | 0.789 ± 0.013 | 0.681 ± 0.026 |
| small ResNet, mean pool | 0.632 ± 0.020 | 0.545 ± 0.057 | 0.785 ± 0.045 | 0.819 ± 0.015 | 0.652 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 382.4 | 254.6 | 102.8 | 258.2 |
| small ResNet, mean pool | 347.0 | 290.0 | 77.6 | 283.4 |
