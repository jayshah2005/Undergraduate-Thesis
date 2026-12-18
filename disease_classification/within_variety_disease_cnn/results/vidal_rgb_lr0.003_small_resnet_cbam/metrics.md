# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.534 ± 0.142 | 0.408 ± 0.210 | 0.549 ± 0.182 | 0.091 ± 0.020 | 0.146 ± 0.039 |
| small ResNet + CBAM, mean pool | 0.585 ± 0.075 | 0.308 ± 0.161 | 0.617 ± 0.101 | 0.081 ± 0.024 | 0.127 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10.6 | 15.4 | 101.0 | 123.0 |
| small ResNet + CBAM, mean pool | 8.0 | 18.0 | 85.8 | 138.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.470 ± 0.012 | 0.382 ± 0.016 | 0.668 ± 0.028 | 0.721 ± 0.016 | 0.499 ± 0.015 |
| small ResNet + CBAM, mean pool | 0.493 ± 0.009 | 0.457 ± 0.028 | 0.574 ± 0.043 | 0.707 ± 0.010 | 0.554 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66.0 | 107.0 | 25.6 | 51.4 |
| small ResNet + CBAM, mean pool | 79.0 | 94.0 | 32.8 | 44.2 |
