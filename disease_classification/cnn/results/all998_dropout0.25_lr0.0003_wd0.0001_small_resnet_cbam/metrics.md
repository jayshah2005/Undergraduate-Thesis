# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.634 ± 0.020 | 0.812 ± 0.028 | 0.573 ± 0.023 | 0.396 ± 0.017 | 0.533 ± 0.019 |
| small ResNet + CBAM, mean pool | 0.650 ± 0.025 | 0.814 ± 0.066 | 0.593 ± 0.048 | 0.409 ± 0.020 | 0.544 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 208.0 | 48.0 | 317.0 | 425.0 |
| small ResNet + CBAM, mean pool | 208.4 | 47.6 | 302.0 | 440.0 |
