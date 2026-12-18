# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.561 ± 0.033 | 0.591 ± 0.097 | 0.539 ± 0.095 | 0.495 ± 0.028 | 0.535 ± 0.044 |
| small ResNet + ECA, mean pool | 0.539 ± 0.048 | 0.520 ± 0.077 | 0.553 ± 0.115 | 0.473 ± 0.042 | 0.492 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 63.2 | 43.8 | 65.0 | 76.0 |
| small ResNet + ECA, mean pool | 55.6 | 51.4 | 63.0 | 78.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.513 ± 0.019 | 0.397 ± 0.167 | 0.651 ± 0.177 | 0.585 ± 0.029 | 0.453 ± 0.119 |
| small ResNet + ECA, mean pool | 0.506 ± 0.041 | 0.477 ± 0.254 | 0.540 ± 0.229 | 0.545 ± 0.040 | 0.481 ± 0.169 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 53.6 | 81.4 | 39.4 | 73.6 |
| small ResNet + ECA, mean pool | 64.4 | 70.6 | 52.0 | 61.0 |
