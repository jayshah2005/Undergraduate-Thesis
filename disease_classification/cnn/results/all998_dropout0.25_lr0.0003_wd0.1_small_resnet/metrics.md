# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.641 ± 0.037 | 0.809 ± 0.053 | 0.584 ± 0.054 | 0.403 ± 0.029 | 0.537 ± 0.029 |
| small ResNet, mean pool | 0.631 ± 0.027 | 0.820 ± 0.034 | 0.566 ± 0.046 | 0.396 ± 0.017 | 0.533 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 207.0 | 49.0 | 309.0 | 433.0 |
| small ResNet, mean pool | 209.8 | 46.2 | 321.8 | 420.2 |
