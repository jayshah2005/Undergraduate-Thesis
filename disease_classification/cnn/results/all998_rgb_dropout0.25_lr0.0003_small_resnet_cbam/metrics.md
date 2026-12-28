# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.625 ± 0.013 | 0.849 ± 0.032 | 0.548 ± 0.028 | 0.393 ± 0.007 | 0.537 ± 0.004 |
| small ResNet + CBAM, mean pool | 0.627 ± 0.021 | 0.835 ± 0.026 | 0.555 ± 0.036 | 0.394 ± 0.013 | 0.535 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 217.4 | 38.6 | 335.6 | 406.4 |
| small ResNet + CBAM, mean pool | 213.8 | 42.2 | 330.2 | 411.8 |
