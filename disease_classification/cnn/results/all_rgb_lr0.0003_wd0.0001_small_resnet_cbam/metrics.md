# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.653 ± 0.016 | 0.593 ± 0.021 | 0.758 ± 0.024 | 0.812 ± 0.016 | 0.686 ± 0.017 |
| small ResNet + CBAM, mean pool | 0.660 ± 0.010 | 0.613 ± 0.024 | 0.744 ± 0.035 | 0.809 ± 0.017 | 0.697 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 378.0 | 259.0 | 87.4 | 273.6 |
| small ResNet + CBAM, mean pool | 390.4 | 246.6 | 92.4 | 268.6 |
