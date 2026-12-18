# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.517 ± 0.130 | 0.338 ± 0.199 | 0.537 ± 0.167 | 0.073 ± 0.021 | 0.117 ± 0.042 |
| small ResNet, mean pool | 0.509 ± 0.081 | 0.323 ± 0.123 | 0.530 ± 0.100 | 0.073 ± 0.021 | 0.118 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 8.8 | 17.2 | 103.6 | 120.4 |
| small ResNet, mean pool | 8.4 | 17.6 | 105.2 | 118.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.495 ± 0.046 | 0.436 ± 0.100 | 0.629 ± 0.078 | 0.724 ± 0.007 | 0.539 ± 0.078 |
| small ResNet, mean pool | 0.478 ± 0.021 | 0.449 ± 0.039 | 0.545 ± 0.039 | 0.689 ± 0.016 | 0.543 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 75.4 | 97.6 | 28.6 | 48.4 |
| small ResNet, mean pool | 77.6 | 95.4 | 35.0 | 42.0 |
