# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.632 ± 0.022 | 0.559 ± 0.049 | 0.760 ± 0.029 | 0.805 ± 0.008 | 0.659 ± 0.034 |
| small ResNet + CBAM, mean pool | 0.628 ± 0.012 | 0.547 ± 0.041 | 0.770 ± 0.051 | 0.809 ± 0.025 | 0.651 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 356.2 | 280.8 | 86.6 | 274.4 |
| small ResNet + CBAM, mean pool | 348.4 | 288.6 | 83.0 | 278.0 |
