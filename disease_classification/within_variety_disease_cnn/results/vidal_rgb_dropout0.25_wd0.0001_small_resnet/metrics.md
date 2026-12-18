# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.461 ± 0.013 | 0.462 ± 0.141 | 0.461 ± 0.024 | 0.089 ± 0.022 | 0.150 ± 0.038 |
| small ResNet, mean pool | 0.449 ± 0.128 | 0.454 ± 0.129 | 0.448 ± 0.158 | 0.087 ± 0.007 | 0.144 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 12.0 | 14.0 | 120.8 | 103.2 |
| small ResNet, mean pool | 11.8 | 14.2 | 123.6 | 100.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.477 ± 0.027 | 0.427 ± 0.070 | 0.590 ± 0.093 | 0.702 ± 0.025 | 0.528 ± 0.051 |
| small ResNet, mean pool | 0.478 ± 0.042 | 0.437 ± 0.068 | 0.571 ± 0.107 | 0.698 ± 0.045 | 0.535 ± 0.056 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 73.8 | 99.2 | 31.6 | 45.4 |
| small ResNet, mean pool | 75.6 | 97.4 | 33.0 | 44.0 |
