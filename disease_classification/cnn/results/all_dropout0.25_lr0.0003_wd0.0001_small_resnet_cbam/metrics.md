# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.651 ± 0.020 | 0.603 ± 0.028 | 0.737 ± 0.018 | 0.801 ± 0.014 | 0.688 ± 0.022 |
| small ResNet + CBAM, mean pool | 0.664 ± 0.023 | 0.628 ± 0.046 | 0.727 ± 0.031 | 0.802 ± 0.012 | 0.704 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 383.8 | 253.2 | 95.0 | 266.0 |
| small ResNet + CBAM, mean pool | 399.8 | 237.2 | 98.6 | 262.4 |
