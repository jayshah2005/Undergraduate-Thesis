# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.637 ± 0.034 | 0.794 ± 0.052 | 0.583 ± 0.056 | 0.398 ± 0.024 | 0.529 ± 0.023 |
| small ResNet + ECA, mean pool | 0.643 ± 0.023 | 0.833 ± 0.040 | 0.577 ± 0.030 | 0.405 ± 0.019 | 0.545 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 203.2 | 52.8 | 309.2 | 432.8 |
| small ResNet + ECA, mean pool | 213.2 | 42.8 | 313.8 | 428.2 |
