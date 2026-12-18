# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.534 ± 0.178 | 0.300 ± 0.177 | 0.562 ± 0.220 | 0.070 ± 0.010 | 0.109 ± 0.028 |
| small ResNet + ECA, mean pool | 0.548 ± 0.070 | 0.308 ± 0.122 | 0.576 ± 0.088 | 0.075 ± 0.022 | 0.120 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 7.8 | 18.2 | 98.2 | 125.8 |
| small ResNet + ECA, mean pool | 8.0 | 18.0 | 95.0 | 129.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.466 ± 0.016 | 0.402 ± 0.048 | 0.608 ± 0.077 | 0.699 ± 0.025 | 0.509 ± 0.037 |
| small ResNet + ECA, mean pool | 0.452 ± 0.015 | 0.383 ± 0.014 | 0.608 ± 0.052 | 0.688 ± 0.026 | 0.491 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69.6 | 103.4 | 30.2 | 46.8 |
| small ResNet + ECA, mean pool | 66.2 | 106.8 | 30.2 | 46.8 |
