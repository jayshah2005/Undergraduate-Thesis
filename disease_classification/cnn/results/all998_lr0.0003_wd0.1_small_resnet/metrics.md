# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.655 ± 0.011 | 0.832 ± 0.054 | 0.594 ± 0.032 | 0.414 ± 0.006 | 0.552 ± 0.010 |
| small ResNet, mean pool | 0.645 ± 0.023 | 0.824 ± 0.035 | 0.583 ± 0.028 | 0.406 ± 0.019 | 0.544 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 213.0 | 43.0 | 301.6 | 440.4 |
| small ResNet, mean pool | 211.0 | 45.0 | 309.4 | 432.6 |
