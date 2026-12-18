# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.641 ± 0.025 | 0.777 ± 0.050 | 0.594 ± 0.037 | 0.398 ± 0.020 | 0.526 ± 0.024 |
| small ResNet, mean pool | 0.645 ± 0.017 | 0.796 ± 0.069 | 0.594 ± 0.032 | 0.403 ± 0.015 | 0.535 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 198.8 | 57.2 | 301.4 | 440.6 |
| small ResNet, mean pool | 203.8 | 52.2 | 301.6 | 440.4 |
