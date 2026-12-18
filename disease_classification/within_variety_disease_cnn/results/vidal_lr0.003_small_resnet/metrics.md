# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.492 ± 0.115 | 0.377 ± 0.137 | 0.505 ± 0.144 | 0.079 ± 0.011 | 0.130 ± 0.024 |
| small ResNet, mean pool | 0.533 ± 0.092 | 0.408 ± 0.089 | 0.547 ± 0.111 | 0.096 ± 0.013 | 0.154 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 9.8 | 16.2 | 110.8 | 113.2 |
| small ResNet, mean pool | 10.6 | 15.4 | 101.4 | 122.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.500 ± 0.028 | 0.465 ± 0.072 | 0.579 ± 0.080 | 0.713 ± 0.015 | 0.560 ± 0.052 |
| small ResNet, mean pool | 0.500 ± 0.059 | 0.473 ± 0.080 | 0.561 ± 0.058 | 0.705 ± 0.046 | 0.564 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 80.4 | 92.6 | 32.4 | 44.6 |
| small ResNet, mean pool | 81.8 | 91.2 | 33.8 | 43.2 |
