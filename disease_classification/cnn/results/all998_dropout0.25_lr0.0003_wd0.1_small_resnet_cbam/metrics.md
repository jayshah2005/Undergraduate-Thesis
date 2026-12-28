# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.644 ± 0.023 | 0.833 ± 0.051 | 0.580 ± 0.021 | 0.406 ± 0.022 | 0.546 ± 0.030 |
| small ResNet + CBAM, mean pool | 0.636 ± 0.020 | 0.827 ± 0.047 | 0.570 ± 0.040 | 0.399 ± 0.012 | 0.538 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 213.2 | 42.8 | 312.0 | 430.0 |
| small ResNet + CBAM, mean pool | 211.8 | 44.2 | 319.4 | 422.6 |
