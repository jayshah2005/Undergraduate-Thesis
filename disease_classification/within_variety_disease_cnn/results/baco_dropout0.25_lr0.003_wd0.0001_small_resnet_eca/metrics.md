# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.562 ± 0.021 | 0.606 ± 0.106 | 0.529 ± 0.092 | 0.495 ± 0.020 | 0.541 ± 0.041 |
| small ResNet + ECA, mean pool | 0.535 ± 0.037 | 0.516 ± 0.044 | 0.550 ± 0.066 | 0.467 ± 0.036 | 0.489 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 64.8 | 42.2 | 66.4 | 74.6 |
| small ResNet + ECA, mean pool | 55.2 | 51.8 | 63.4 | 77.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.505 ± 0.014 | 0.422 ± 0.110 | 0.604 ± 0.124 | 0.564 ± 0.027 | 0.475 ± 0.072 |
| small ResNet + ECA, mean pool | 0.502 ± 0.009 | 0.430 ± 0.219 | 0.588 ± 0.256 | 0.574 ± 0.048 | 0.457 ± 0.138 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 57.0 | 78.0 | 44.8 | 68.2 |
| small ResNet + ECA, mean pool | 58.0 | 77.0 | 46.6 | 66.4 |
