# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.486 ± 0.076 | 0.484 ± 0.184 | 0.488 ± 0.230 | 0.442 ± 0.102 | 0.436 ± 0.085 |
| small ResNet + ECA, mean pool | 0.488 ± 0.061 | 0.518 ± 0.244 | 0.465 ± 0.153 | 0.404 ± 0.095 | 0.444 ± 0.158 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 51.8 | 55.2 | 72.2 | 68.8 |
| small ResNet + ECA, mean pool | 55.4 | 51.6 | 75.4 | 65.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.535 ± 0.021 | 0.498 ± 0.102 | 0.581 ± 0.100 | 0.588 ± 0.020 | 0.534 ± 0.059 |
| small ResNet + ECA, mean pool | 0.521 ± 0.026 | 0.481 ± 0.145 | 0.568 ± 0.125 | 0.570 ± 0.017 | 0.513 ± 0.088 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 67.2 | 67.8 | 47.4 | 65.6 |
| small ResNet + ECA, mean pool | 65.0 | 70.0 | 48.8 | 64.2 |
