# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.645 ± 0.016 | 0.754 ± 0.049 | 0.608 ± 0.031 | 0.399 ± 0.012 | 0.521 ± 0.016 |
| small ResNet + CBAM, mean pool | 0.651 ± 0.015 | 0.742 ± 0.071 | 0.619 ± 0.014 | 0.401 ± 0.020 | 0.521 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 193.0 | 63.0 | 291.0 | 451.0 |
| small ResNet + CBAM, mean pool | 190.0 | 66.0 | 282.8 | 459.2 |
