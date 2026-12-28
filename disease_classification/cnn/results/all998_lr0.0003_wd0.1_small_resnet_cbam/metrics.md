# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.645 ± 0.024 | 0.801 ± 0.063 | 0.591 ± 0.039 | 0.404 ± 0.020 | 0.536 ± 0.027 |
| small ResNet + CBAM, mean pool | 0.643 ± 0.015 | 0.805 ± 0.074 | 0.587 ± 0.016 | 0.402 ± 0.019 | 0.536 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 205.0 | 51.0 | 303.4 | 438.6 |
| small ResNet + CBAM, mean pool | 206.2 | 49.8 | 306.4 | 435.6 |
