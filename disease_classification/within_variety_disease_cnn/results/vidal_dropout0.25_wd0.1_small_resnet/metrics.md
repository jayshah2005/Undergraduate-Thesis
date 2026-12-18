# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.492 ± 0.085 | 0.408 ± 0.140 | 0.502 ± 0.105 | 0.087 ± 0.020 | 0.142 ± 0.033 |
| small ResNet, mean pool | 0.431 ± 0.068 | 0.500 ± 0.086 | 0.423 ± 0.081 | 0.092 ± 0.012 | 0.155 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 10.6 | 15.4 | 111.6 | 112.4 |
| small ResNet, mean pool | 13.0 | 13.0 | 129.2 | 94.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.496 ± 0.076 | 0.442 ± 0.192 | 0.618 ± 0.194 | 0.736 ± 0.064 | 0.527 ± 0.157 |
| small ResNet, mean pool | 0.518 ± 0.043 | 0.509 ± 0.070 | 0.540 ± 0.051 | 0.712 ± 0.025 | 0.592 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 76.4 | 96.6 | 29.4 | 47.6 |
| small ResNet, mean pool | 88.0 | 85.0 | 35.4 | 41.6 |
