# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.647 ± 0.023 | 0.795 ± 0.048 | 0.596 ± 0.044 | 0.405 ± 0.016 | 0.536 ± 0.014 |
| small ResNet + ECA, mean pool | 0.636 ± 0.026 | 0.754 ± 0.064 | 0.596 ± 0.040 | 0.392 ± 0.022 | 0.515 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 203.6 | 52.4 | 299.8 | 442.2 |
| small ResNet + ECA, mean pool | 193.0 | 63.0 | 299.8 | 442.2 |
