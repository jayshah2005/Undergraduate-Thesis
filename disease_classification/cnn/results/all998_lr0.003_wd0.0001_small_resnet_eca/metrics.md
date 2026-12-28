# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.636 ± 0.025 | 0.786 ± 0.051 | 0.584 ± 0.038 | 0.395 ± 0.019 | 0.526 ± 0.023 |
| small ResNet + ECA, mean pool | 0.640 ± 0.025 | 0.773 ± 0.034 | 0.595 ± 0.040 | 0.398 ± 0.018 | 0.525 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 201.2 | 54.8 | 308.4 | 433.6 |
| small ResNet + ECA, mean pool | 197.8 | 58.2 | 300.8 | 441.2 |
