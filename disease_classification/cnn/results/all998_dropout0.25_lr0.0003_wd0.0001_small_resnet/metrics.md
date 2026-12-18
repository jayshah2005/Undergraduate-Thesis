# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.638 ± 0.015 | 0.826 ± 0.040 | 0.573 ± 0.015 | 0.400 ± 0.014 | 0.539 ± 0.021 |
| small ResNet, mean pool | 0.642 ± 0.037 | 0.786 ± 0.068 | 0.592 ± 0.054 | 0.401 ± 0.028 | 0.530 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 211.4 | 44.6 | 317.0 | 425.0 |
| small ResNet, mean pool | 201.2 | 54.8 | 302.6 | 439.4 |
