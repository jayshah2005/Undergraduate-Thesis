# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.643 ± 0.036 | 0.814 ± 0.048 | 0.584 ± 0.045 | 0.404 ± 0.030 | 0.539 ± 0.033 |
| small ResNet, mean pool | 0.650 ± 0.025 | 0.781 ± 0.036 | 0.605 ± 0.037 | 0.406 ± 0.019 | 0.534 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 208.4 | 47.6 | 309.0 | 433.0 |
| small ResNet, mean pool | 200.0 | 56.0 | 293.0 | 449.0 |
