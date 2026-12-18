# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.471 ± 0.122 | 0.408 ± 0.138 | 0.479 ± 0.148 | 0.084 ± 0.020 | 0.138 ± 0.030 |
| small ResNet + CBAM, mean pool | 0.389 ± 0.070 | 0.577 ± 0.122 | 0.367 ± 0.091 | 0.095 ± 0.009 | 0.163 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10.6 | 15.4 | 116.8 | 107.2 |
| small ResNet + CBAM, mean pool | 15.0 | 11.0 | 141.8 | 82.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.472 ± 0.036 | 0.431 ± 0.071 | 0.564 ± 0.046 | 0.688 ± 0.020 | 0.528 ± 0.060 |
| small ResNet + CBAM, mean pool | 0.471 ± 0.038 | 0.403 ± 0.072 | 0.623 ± 0.057 | 0.705 ± 0.023 | 0.511 ± 0.066 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 74.6 | 98.4 | 33.6 | 43.4 |
| small ResNet + CBAM, mean pool | 69.8 | 103.2 | 29.0 | 48.0 |
