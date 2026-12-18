# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.385 ± 0.060 | 0.485 ± 0.138 | 0.373 ± 0.081 | 0.081 ± 0.014 | 0.139 ± 0.025 |
| small ResNet + CBAM, mean pool | 0.370 ± 0.052 | 0.585 ± 0.069 | 0.346 ± 0.059 | 0.094 ± 0.011 | 0.162 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 12.6 | 13.4 | 140.4 | 83.6 |
| small ResNet + CBAM, mean pool | 15.2 | 10.8 | 146.6 | 77.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.484 ± 0.032 | 0.437 ± 0.048 | 0.590 ± 0.052 | 0.705 ± 0.028 | 0.539 ± 0.043 |
| small ResNet + CBAM, mean pool | 0.520 ± 0.061 | 0.512 ± 0.093 | 0.538 ± 0.060 | 0.711 ± 0.040 | 0.593 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 75.6 | 97.4 | 31.6 | 45.4 |
| small ResNet + CBAM, mean pool | 88.6 | 84.4 | 35.6 | 41.4 |
