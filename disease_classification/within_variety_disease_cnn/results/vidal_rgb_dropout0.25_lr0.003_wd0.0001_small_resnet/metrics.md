# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.467 ± 0.111 | 0.415 ± 0.191 | 0.473 ± 0.145 | 0.081 ± 0.017 | 0.134 ± 0.034 |
| small ResNet, mean pool | 0.492 ± 0.128 | 0.369 ± 0.148 | 0.506 ± 0.159 | 0.077 ± 0.019 | 0.127 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 10.8 | 15.2 | 118.0 | 106.0 |
| small ResNet, mean pool | 9.6 | 16.4 | 110.6 | 113.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.502 ± 0.043 | 0.472 ± 0.086 | 0.569 ± 0.094 | 0.711 ± 0.034 | 0.564 ± 0.065 |
| small ResNet, mean pool | 0.478 ± 0.014 | 0.446 ± 0.024 | 0.548 ± 0.044 | 0.690 ± 0.017 | 0.542 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 81.6 | 91.4 | 33.2 | 43.8 |
| small ResNet, mean pool | 77.2 | 95.8 | 34.8 | 42.2 |
