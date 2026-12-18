# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.480 ± 0.075 | 0.446 ± 0.084 | 0.484 ± 0.087 | 0.092 ± 0.017 | 0.152 ± 0.026 |
| small ResNet, mean pool | 0.430 ± 0.126 | 0.423 ± 0.122 | 0.430 ± 0.154 | 0.079 ± 0.007 | 0.132 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 11.6 | 14.4 | 115.6 | 108.4 |
| small ResNet, mean pool | 11.0 | 15.0 | 127.6 | 96.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.477 ± 0.025 | 0.437 ± 0.064 | 0.566 ± 0.071 | 0.694 ± 0.012 | 0.534 ± 0.048 |
| small ResNet, mean pool | 0.482 ± 0.036 | 0.449 ± 0.052 | 0.556 ± 0.079 | 0.695 ± 0.036 | 0.544 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 75.6 | 97.4 | 33.4 | 43.6 |
| small ResNet, mean pool | 77.6 | 95.4 | 34.2 | 42.8 |
