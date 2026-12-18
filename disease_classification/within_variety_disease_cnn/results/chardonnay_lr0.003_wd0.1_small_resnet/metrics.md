# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.541 ± 0.011 | 0.603 ± 0.047 | 0.481 ± 0.061 | 0.526 ± 0.012 | 0.561 ± 0.017 |
| small ResNet, mean pool | 0.542 ± 0.019 | 0.556 ± 0.117 | 0.530 ± 0.112 | 0.531 ± 0.017 | 0.537 ± 0.064 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 73.6 | 48.4 | 66.4 | 61.6 |
| small ResNet, mean pool | 67.8 | 54.2 | 60.2 | 67.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.599 ± 0.066 | 0.509 ± 0.073 | 0.648 ± 0.119 | 0.451 ± 0.068 | 0.473 ± 0.044 |
| small ResNet, mean pool | 0.643 ± 0.037 | 0.398 ± 0.049 | 0.777 ± 0.055 | 0.497 ± 0.066 | 0.440 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 44.8 | 43.2 | 57.0 | 105.0 |
| small ResNet, mean pool | 35.0 | 53.0 | 36.2 | 125.8 |
