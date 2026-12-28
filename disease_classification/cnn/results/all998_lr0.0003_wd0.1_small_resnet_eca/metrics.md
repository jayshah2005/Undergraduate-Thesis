# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.645 ± 0.019 | 0.820 ± 0.053 | 0.585 ± 0.025 | 0.405 ± 0.019 | 0.542 ± 0.026 |
| small ResNet + ECA, mean pool | 0.655 ± 0.015 | 0.812 ± 0.038 | 0.600 ± 0.028 | 0.412 ± 0.011 | 0.547 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 210.0 | 46.0 | 308.2 | 433.8 |
| small ResNet + ECA, mean pool | 208.0 | 48.0 | 296.8 | 445.2 |
