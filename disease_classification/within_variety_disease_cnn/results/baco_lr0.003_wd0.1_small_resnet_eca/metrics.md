# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.540 ± 0.021 | 0.516 ± 0.037 | 0.559 ± 0.059 | 0.471 ± 0.019 | 0.492 ± 0.014 |
| small ResNet + ECA, mean pool | 0.548 ± 0.046 | 0.516 ± 0.091 | 0.572 ± 0.095 | 0.480 ± 0.054 | 0.494 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 55.2 | 51.8 | 62.2 | 78.8 |
| small ResNet + ECA, mean pool | 55.2 | 51.8 | 60.4 | 80.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.515 ± 0.030 | 0.468 ± 0.121 | 0.570 ± 0.121 | 0.565 ± 0.029 | 0.505 ± 0.079 |
| small ResNet + ECA, mean pool | 0.506 ± 0.019 | 0.455 ± 0.148 | 0.566 ± 0.214 | 0.566 ± 0.035 | 0.492 ± 0.063 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 63.2 | 71.8 | 48.6 | 64.4 |
| small ResNet + ECA, mean pool | 61.4 | 73.6 | 49.0 | 64.0 |
