# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.484 ± 0.055 | 0.366 ± 0.161 | 0.573 ± 0.146 | 0.387 ± 0.097 | 0.368 ± 0.118 |
| small ResNet + CBAM, mean pool | 0.535 ± 0.038 | 0.293 ± 0.069 | 0.718 ± 0.109 | 0.451 ± 0.052 | 0.349 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 39.2 | 67.8 | 60.2 | 80.8 |
| small ResNet + CBAM, mean pool | 31.4 | 75.6 | 39.8 | 101.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.519 ± 0.019 | 0.431 ± 0.058 | 0.625 ± 0.072 | 0.580 ± 0.028 | 0.493 ± 0.036 |
| small ResNet + CBAM, mean pool | 0.528 ± 0.017 | 0.471 ± 0.065 | 0.596 ± 0.093 | 0.586 ± 0.029 | 0.519 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 58.2 | 76.8 | 42.4 | 70.6 |
| small ResNet + CBAM, mean pool | 63.6 | 71.4 | 45.6 | 67.4 |
