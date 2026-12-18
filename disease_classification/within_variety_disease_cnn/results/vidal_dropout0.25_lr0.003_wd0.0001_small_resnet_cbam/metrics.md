# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.416 ± 0.084 | 0.508 ± 0.100 | 0.405 ± 0.103 | 0.090 ± 0.009 | 0.153 ± 0.016 |
| small ResNet + CBAM, mean pool | 0.393 ± 0.093 | 0.485 ± 0.165 | 0.382 ± 0.121 | 0.081 ± 0.016 | 0.139 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 13.2 | 12.8 | 133.2 | 90.8 |
| small ResNet + CBAM, mean pool | 12.6 | 13.4 | 138.4 | 85.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.515 ± 0.052 | 0.520 ± 0.088 | 0.504 ± 0.081 | 0.701 ± 0.035 | 0.595 ± 0.062 |
| small ResNet + CBAM, mean pool | 0.502 ± 0.040 | 0.490 ± 0.091 | 0.530 ± 0.088 | 0.701 ± 0.019 | 0.573 ± 0.060 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 90.0 | 83.0 | 38.2 | 38.8 |
| small ResNet + CBAM, mean pool | 84.8 | 88.2 | 36.2 | 40.8 |
