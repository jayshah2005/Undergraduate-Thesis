# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.637 ± 0.021 | 0.806 ± 0.025 | 0.579 ± 0.026 | 0.398 ± 0.017 | 0.533 ± 0.018 |
| small ResNet, mean pool | 0.647 ± 0.024 | 0.774 ± 0.086 | 0.604 ± 0.060 | 0.403 ± 0.011 | 0.529 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 206.4 | 49.6 | 312.6 | 429.4 |
| small ResNet, mean pool | 198.2 | 57.8 | 294.2 | 447.8 |
