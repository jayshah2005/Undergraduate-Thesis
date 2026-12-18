# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.487 ± 0.110 | 0.431 ± 0.092 | 0.494 ± 0.132 | 0.091 ± 0.012 | 0.149 ± 0.016 |
| small ResNet, mean pool | 0.536 ± 0.099 | 0.431 ± 0.088 | 0.548 ± 0.118 | 0.101 ± 0.014 | 0.163 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 11.2 | 14.8 | 113.4 | 110.6 |
| small ResNet, mean pool | 11.2 | 14.8 | 101.2 | 122.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.478 ± 0.039 | 0.431 ± 0.110 | 0.584 ± 0.148 | 0.704 ± 0.033 | 0.526 ± 0.089 |
| small ResNet, mean pool | 0.479 ± 0.027 | 0.439 ± 0.076 | 0.569 ± 0.099 | 0.698 ± 0.018 | 0.535 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 74.6 | 98.4 | 32.0 | 45.0 |
| small ResNet, mean pool | 76.0 | 97.0 | 33.2 | 43.8 |
