# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.644 ± 0.019 | 0.818 ± 0.044 | 0.584 ± 0.030 | 0.404 ± 0.015 | 0.541 ± 0.019 |
| small ResNet + ECA, mean pool | 0.643 ± 0.030 | 0.807 ± 0.044 | 0.587 ± 0.050 | 0.404 ± 0.023 | 0.538 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 209.4 | 46.6 | 308.8 | 433.2 |
| small ResNet + ECA, mean pool | 206.6 | 49.4 | 306.4 | 435.6 |
