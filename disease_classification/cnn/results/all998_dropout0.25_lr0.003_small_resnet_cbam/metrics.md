# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.656 ± 0.019 | 0.773 ± 0.047 | 0.615 ± 0.038 | 0.410 ± 0.014 | 0.535 ± 0.013 |
| small ResNet + CBAM, mean pool | 0.628 ± 0.012 | 0.752 ± 0.051 | 0.585 ± 0.027 | 0.385 ± 0.010 | 0.509 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 197.8 | 58.2 | 285.4 | 456.6 |
| small ResNet + CBAM, mean pool | 192.6 | 63.4 | 307.6 | 434.4 |
