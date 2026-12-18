# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.512 ± 0.157 | 0.431 ± 0.233 | 0.521 ± 0.198 | 0.091 ± 0.024 | 0.147 ± 0.046 |
| small ResNet + CBAM, mean pool | 0.495 ± 0.182 | 0.438 ± 0.236 | 0.502 ± 0.230 | 0.091 ± 0.012 | 0.146 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 11.2 | 14.8 | 107.2 | 116.8 |
| small ResNet + CBAM, mean pool | 11.4 | 14.6 | 111.6 | 112.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.485 ± 0.016 | 0.431 ± 0.043 | 0.605 ± 0.062 | 0.711 ± 0.019 | 0.536 ± 0.031 |
| small ResNet + CBAM, mean pool | 0.472 ± 0.023 | 0.403 ± 0.024 | 0.626 ± 0.049 | 0.708 ± 0.029 | 0.514 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 74.6 | 98.4 | 30.4 | 46.6 |
| small ResNet + CBAM, mean pool | 69.8 | 103.2 | 28.8 | 48.2 |
