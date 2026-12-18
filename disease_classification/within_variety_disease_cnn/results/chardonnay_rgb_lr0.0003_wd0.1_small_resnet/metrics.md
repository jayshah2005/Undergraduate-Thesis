# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.566 ± 0.028 | 0.461 ± 0.061 | 0.666 ± 0.102 | 0.574 ± 0.040 | 0.507 ± 0.028 |
| small ResNet, mean pool | 0.558 ± 0.021 | 0.493 ± 0.028 | 0.620 ± 0.047 | 0.554 ± 0.027 | 0.522 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 56.2 | 65.8 | 42.8 | 85.2 |
| small ResNet, mean pool | 60.2 | 61.8 | 48.6 | 79.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.613 ± 0.051 | 0.475 ± 0.054 | 0.688 ± 0.087 | 0.459 ± 0.062 | 0.464 ± 0.042 |
| small ResNet, mean pool | 0.545 ± 0.060 | 0.525 ± 0.066 | 0.556 ± 0.098 | 0.394 ± 0.048 | 0.448 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 41.8 | 46.2 | 50.6 | 111.4 |
| small ResNet, mean pool | 46.2 | 41.8 | 72.0 | 90.0 |
