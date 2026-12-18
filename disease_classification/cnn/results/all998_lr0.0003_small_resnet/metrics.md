# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.634 ± 0.028 | 0.803 ± 0.062 | 0.575 ± 0.042 | 0.395 ± 0.022 | 0.529 ± 0.028 |
| small ResNet, mean pool | 0.644 ± 0.025 | 0.832 ± 0.032 | 0.579 ± 0.040 | 0.406 ± 0.017 | 0.545 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 205.6 | 50.4 | 315.0 | 427.0 |
| small ResNet, mean pool | 213.0 | 43.0 | 312.6 | 429.4 |
