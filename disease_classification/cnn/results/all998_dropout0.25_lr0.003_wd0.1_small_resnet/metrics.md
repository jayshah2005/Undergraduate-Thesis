# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.620 ± 0.020 | 0.833 ± 0.037 | 0.547 ± 0.028 | 0.388 ± 0.016 | 0.529 ± 0.019 |
| small ResNet, mean pool | 0.636 ± 0.041 | 0.761 ± 0.082 | 0.593 ± 0.055 | 0.394 ± 0.035 | 0.518 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 213.2 | 42.8 | 336.2 | 405.8 |
| small ResNet, mean pool | 194.8 | 61.2 | 301.8 | 440.2 |
