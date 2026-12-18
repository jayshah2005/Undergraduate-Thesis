# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.548 ± 0.042 | 0.477 ± 0.110 | 0.616 ± 0.108 | 0.545 ± 0.060 | 0.503 ± 0.070 |
| small ResNet, mean pool | 0.559 ± 0.019 | 0.518 ± 0.055 | 0.598 ± 0.069 | 0.553 ± 0.024 | 0.533 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58.2 | 63.8 | 49.2 | 78.8 |
| small ResNet, mean pool | 63.2 | 58.8 | 51.4 | 76.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.570 ± 0.073 | 0.414 ± 0.085 | 0.656 ± 0.157 | 0.413 ± 0.065 | 0.403 ± 0.018 |
| small ResNet, mean pool | 0.554 ± 0.090 | 0.507 ± 0.083 | 0.580 ± 0.181 | 0.413 ± 0.067 | 0.446 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 36.4 | 51.6 | 55.8 | 106.2 |
| small ResNet, mean pool | 44.6 | 43.4 | 68.0 | 94.0 |
