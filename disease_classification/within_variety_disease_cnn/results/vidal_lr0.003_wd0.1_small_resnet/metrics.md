# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.470 ± 0.082 | 0.400 ± 0.097 | 0.479 ± 0.100 | 0.082 ± 0.013 | 0.136 ± 0.021 |
| small ResNet, mean pool | 0.468 ± 0.167 | 0.385 ± 0.188 | 0.478 ± 0.207 | 0.076 ± 0.018 | 0.124 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 10.4 | 15.6 | 116.8 | 107.2 |
| small ResNet, mean pool | 10.0 | 16.0 | 117.0 | 107.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.519 ± 0.026 | 0.531 ± 0.050 | 0.494 ± 0.046 | 0.702 ± 0.014 | 0.603 ± 0.035 |
| small ResNet, mean pool | 0.481 ± 0.035 | 0.423 ± 0.046 | 0.610 ± 0.116 | 0.714 ± 0.061 | 0.529 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 91.8 | 81.2 | 39.0 | 38.0 |
| small ResNet, mean pool | 73.2 | 99.8 | 30.0 | 47.0 |
