# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.562 ± 0.198 | 0.369 ± 0.295 | 0.585 ± 0.254 | 0.080 ± 0.038 | 0.127 ± 0.070 |
| small ResNet + CBAM, mean pool | 0.600 ± 0.085 | 0.338 ± 0.166 | 0.630 ± 0.113 | 0.091 ± 0.022 | 0.142 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 9.6 | 16.4 | 93.0 | 131.0 |
| small ResNet + CBAM, mean pool | 8.8 | 17.2 | 82.8 | 141.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.468 ± 0.003 | 0.413 ± 0.041 | 0.592 ± 0.083 | 0.697 ± 0.021 | 0.517 ± 0.025 |
| small ResNet + CBAM, mean pool | 0.474 ± 0.011 | 0.403 ± 0.037 | 0.634 ± 0.085 | 0.715 ± 0.030 | 0.514 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 71.4 | 101.6 | 31.4 | 45.6 |
| small ResNet + CBAM, mean pool | 69.8 | 103.2 | 28.2 | 48.8 |
