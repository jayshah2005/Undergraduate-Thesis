# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.461 ± 0.109 | 0.462 ± 0.141 | 0.461 ± 0.133 | 0.091 ± 0.017 | 0.150 ± 0.029 |
| small ResNet, mean pool | 0.480 ± 0.069 | 0.508 ± 0.100 | 0.477 ± 0.085 | 0.101 ± 0.011 | 0.168 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 12.0 | 14.0 | 120.8 | 103.2 |
| small ResNet, mean pool | 13.2 | 12.8 | 117.2 | 106.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.482 ± 0.058 | 0.435 ± 0.109 | 0.587 ± 0.124 | 0.702 ± 0.049 | 0.531 ± 0.092 |
| small ResNet, mean pool | 0.482 ± 0.023 | 0.447 ± 0.082 | 0.558 ± 0.121 | 0.698 ± 0.028 | 0.541 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 75.2 | 97.8 | 31.8 | 45.2 |
| small ResNet, mean pool | 77.4 | 95.6 | 34.0 | 43.0 |
