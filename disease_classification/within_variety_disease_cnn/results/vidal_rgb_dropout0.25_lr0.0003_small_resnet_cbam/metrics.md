# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.566 ± 0.156 | 0.346 ± 0.280 | 0.592 ± 0.201 | 0.071 ± 0.052 | 0.117 ± 0.087 |
| small ResNet + CBAM, mean pool | 0.556 ± 0.091 | 0.400 ± 0.175 | 0.574 ± 0.122 | 0.093 ± 0.022 | 0.150 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 9.0 | 17.0 | 91.4 | 132.6 |
| small ResNet + CBAM, mean pool | 10.4 | 15.6 | 95.4 | 128.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.466 ± 0.015 | 0.403 ± 0.040 | 0.605 ± 0.051 | 0.697 ± 0.013 | 0.510 ± 0.030 |
| small ResNet + CBAM, mean pool | 0.473 ± 0.012 | 0.400 ± 0.043 | 0.636 ± 0.108 | 0.717 ± 0.041 | 0.511 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 69.8 | 103.2 | 30.4 | 46.6 |
| small ResNet + CBAM, mean pool | 69.2 | 103.8 | 28.0 | 49.0 |
