# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.649 ± 0.016 | 0.603 ± 0.044 | 0.732 ± 0.050 | 0.800 ± 0.020 | 0.686 ± 0.024 |
| small ResNet, mean pool | 0.665 ± 0.011 | 0.637 ± 0.035 | 0.715 ± 0.035 | 0.798 ± 0.012 | 0.708 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 383.8 | 253.2 | 96.6 | 264.4 |
| small ResNet, mean pool | 405.8 | 231.2 | 103.0 | 258.0 |
