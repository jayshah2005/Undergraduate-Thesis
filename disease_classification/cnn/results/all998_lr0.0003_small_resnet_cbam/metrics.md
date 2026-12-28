# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.651 ± 0.016 | 0.807 ± 0.053 | 0.596 ± 0.034 | 0.409 ± 0.012 | 0.542 ± 0.015 |
| small ResNet + CBAM, mean pool | 0.645 ± 0.027 | 0.815 ± 0.045 | 0.586 ± 0.032 | 0.405 ± 0.024 | 0.541 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 206.6 | 49.4 | 299.4 | 442.6 |
| small ResNet + CBAM, mean pool | 208.6 | 47.4 | 307.0 | 435.0 |
