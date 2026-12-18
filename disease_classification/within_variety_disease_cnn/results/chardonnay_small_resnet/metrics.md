# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.553 ± 0.029 | 0.554 ± 0.099 | 0.552 ± 0.115 | 0.544 ± 0.036 | 0.544 ± 0.049 |
| small ResNet, mean pool | 0.555 ± 0.019 | 0.562 ± 0.055 | 0.548 ± 0.081 | 0.545 ± 0.022 | 0.552 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 67.6 | 54.4 | 57.4 | 70.6 |
| small ResNet, mean pool | 68.6 | 53.4 | 57.8 | 70.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.588 ± 0.037 | 0.450 ± 0.076 | 0.663 ± 0.076 | 0.423 ± 0.042 | 0.433 ± 0.043 |
| small ResNet, mean pool | 0.582 ± 0.037 | 0.491 ± 0.085 | 0.631 ± 0.096 | 0.423 ± 0.031 | 0.450 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 39.6 | 48.4 | 54.6 | 107.4 |
| small ResNet, mean pool | 43.2 | 44.8 | 59.8 | 102.2 |
