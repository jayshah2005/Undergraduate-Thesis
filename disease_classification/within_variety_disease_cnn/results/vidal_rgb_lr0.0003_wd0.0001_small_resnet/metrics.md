# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.586 ± 0.141 | 0.331 ± 0.199 | 0.615 ± 0.179 | 0.089 ± 0.022 | 0.136 ± 0.038 |
| small ResNet, mean pool | 0.569 ± 0.179 | 0.285 ± 0.182 | 0.602 ± 0.220 | 0.074 ± 0.013 | 0.113 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 8.6 | 17.4 | 86.2 | 137.8 |
| small ResNet, mean pool | 7.4 | 18.6 | 89.2 | 134.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.472 ± 0.037 | 0.417 ± 0.065 | 0.595 ± 0.068 | 0.698 ± 0.028 | 0.520 ± 0.055 |
| small ResNet, mean pool | 0.466 ± 0.010 | 0.420 ± 0.038 | 0.571 ± 0.082 | 0.689 ± 0.023 | 0.520 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 72.2 | 100.8 | 31.2 | 45.8 |
| small ResNet, mean pool | 72.6 | 100.4 | 33.0 | 44.0 |
