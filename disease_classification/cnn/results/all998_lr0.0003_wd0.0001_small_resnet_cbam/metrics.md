# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.646 ± 0.020 | 0.813 ± 0.080 | 0.588 ± 0.031 | 0.405 ± 0.020 | 0.540 ± 0.034 |
| small ResNet + CBAM, mean pool | 0.647 ± 0.031 | 0.795 ± 0.038 | 0.596 ± 0.039 | 0.405 ± 0.027 | 0.537 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 208.2 | 47.8 | 305.4 | 436.6 |
| small ResNet + CBAM, mean pool | 203.4 | 52.6 | 299.4 | 442.6 |
