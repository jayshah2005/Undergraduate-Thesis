# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.554 ± 0.056 | 0.542 ± 0.074 | 0.563 ± 0.130 | 0.491 ± 0.048 | 0.511 ± 0.038 |
| small ResNet, mean pool | 0.562 ± 0.038 | 0.594 ± 0.121 | 0.538 ± 0.067 | 0.491 ± 0.041 | 0.535 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58.0 | 49.0 | 61.6 | 79.4 |
| small ResNet, mean pool | 63.6 | 43.4 | 65.2 | 75.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.508 ± 0.031 | 0.375 ± 0.134 | 0.667 ± 0.158 | 0.581 ± 0.047 | 0.443 ± 0.095 |
| small ResNet, mean pool | 0.512 ± 0.032 | 0.489 ± 0.107 | 0.540 ± 0.159 | 0.566 ± 0.045 | 0.517 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 50.6 | 84.4 | 37.6 | 75.4 |
| small ResNet, mean pool | 66.0 | 69.0 | 52.0 | 61.0 |
