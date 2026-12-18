# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.487 ± 0.103 | 0.362 ± 0.148 | 0.502 ± 0.130 | 0.076 ± 0.015 | 0.124 ± 0.028 |
| small ResNet, mean pool | 0.530 ± 0.047 | 0.392 ± 0.092 | 0.546 ± 0.057 | 0.091 ± 0.017 | 0.147 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 9.4 | 16.6 | 111.6 | 112.4 |
| small ResNet, mean pool | 10.2 | 15.8 | 101.8 | 122.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.523 ± 0.029 | 0.502 ± 0.062 | 0.571 ± 0.110 | 0.727 ± 0.038 | 0.591 ± 0.042 |
| small ResNet, mean pool | 0.482 ± 0.047 | 0.449 ± 0.094 | 0.556 ± 0.086 | 0.693 ± 0.031 | 0.541 ± 0.070 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 86.8 | 86.2 | 33.0 | 44.0 |
| small ResNet, mean pool | 77.6 | 95.4 | 34.2 | 42.8 |
