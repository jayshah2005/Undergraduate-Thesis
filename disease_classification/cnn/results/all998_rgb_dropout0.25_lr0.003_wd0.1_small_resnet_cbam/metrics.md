# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.609 ± 0.024 | 0.876 ± 0.040 | 0.517 ± 0.038 | 0.385 ± 0.016 | 0.535 ± 0.017 |
| small ResNet + CBAM, mean pool | 0.610 ± 0.023 | 0.816 ± 0.016 | 0.539 ± 0.031 | 0.380 ± 0.016 | 0.518 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 224.2 | 31.8 | 358.6 | 383.4 |
| small ResNet + CBAM, mean pool | 209.0 | 47.0 | 342.0 | 400.0 |
