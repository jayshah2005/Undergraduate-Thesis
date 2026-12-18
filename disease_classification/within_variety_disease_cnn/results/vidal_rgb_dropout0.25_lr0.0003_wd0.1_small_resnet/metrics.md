# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.579 ± 0.150 | 0.292 ± 0.155 | 0.613 ± 0.185 | 0.079 ± 0.018 | 0.122 ± 0.032 |
| small ResNet, mean pool | 0.529 ± 0.171 | 0.362 ± 0.165 | 0.548 ± 0.210 | 0.085 ± 0.004 | 0.134 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 7.6 | 18.4 | 86.8 | 137.2 |
| small ResNet, mean pool | 9.4 | 16.6 | 101.2 | 122.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.478 ± 0.008 | 0.430 ± 0.040 | 0.587 ± 0.079 | 0.703 ± 0.023 | 0.532 ± 0.026 |
| small ResNet, mean pool | 0.454 ± 0.019 | 0.403 ± 0.028 | 0.566 ± 0.089 | 0.679 ± 0.036 | 0.505 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 74.4 | 98.6 | 31.8 | 45.2 |
| small ResNet, mean pool | 69.8 | 103.2 | 33.4 | 43.6 |
