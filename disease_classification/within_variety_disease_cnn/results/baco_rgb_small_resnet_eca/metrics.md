# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.531 ± 0.076 | 0.525 ± 0.187 | 0.536 ± 0.238 | 0.486 ± 0.087 | 0.481 ± 0.076 |
| small ResNet + ECA, mean pool | 0.531 ± 0.054 | 0.555 ± 0.106 | 0.513 ± 0.086 | 0.464 ± 0.056 | 0.503 ± 0.070 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 56.2 | 50.8 | 65.4 | 75.6 |
| small ResNet + ECA, mean pool | 59.4 | 47.6 | 68.6 | 72.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.532 ± 0.017 | 0.542 ± 0.104 | 0.520 ± 0.110 | 0.576 ± 0.019 | 0.554 ± 0.050 |
| small ResNet + ECA, mean pool | 0.532 ± 0.038 | 0.449 ± 0.130 | 0.632 ± 0.158 | 0.604 ± 0.080 | 0.504 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 73.2 | 61.8 | 54.2 | 58.8 |
| small ResNet + ECA, mean pool | 60.6 | 74.4 | 41.6 | 71.4 |
