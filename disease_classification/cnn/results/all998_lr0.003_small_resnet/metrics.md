# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.641 ± 0.011 | 0.816 ± 0.049 | 0.581 ± 0.025 | 0.402 ± 0.009 | 0.538 ± 0.015 |
| small ResNet, mean pool | 0.631 ± 0.030 | 0.797 ± 0.050 | 0.573 ± 0.053 | 0.393 ± 0.019 | 0.526 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 208.8 | 47.2 | 311.0 | 431.0 |
| small ResNet, mean pool | 204.0 | 52.0 | 316.6 | 425.4 |
