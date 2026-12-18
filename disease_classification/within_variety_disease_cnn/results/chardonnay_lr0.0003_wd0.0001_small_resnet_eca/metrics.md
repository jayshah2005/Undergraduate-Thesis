# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.547 ± 0.030 | 0.469 ± 0.120 | 0.622 ± 0.105 | 0.542 ± 0.040 | 0.497 ± 0.070 |
| small ResNet + ECA, mean pool | 0.554 ± 0.030 | 0.518 ± 0.109 | 0.589 ± 0.146 | 0.553 ± 0.039 | 0.527 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 57.2 | 64.8 | 48.4 | 79.6 |
| small ResNet + ECA, mean pool | 63.2 | 58.8 | 52.6 | 75.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.537 ± 0.098 | 0.455 ± 0.138 | 0.581 ± 0.221 | 0.402 ± 0.097 | 0.404 ± 0.035 |
| small ResNet + ECA, mean pool | 0.572 ± 0.090 | 0.461 ± 0.044 | 0.632 ± 0.144 | 0.421 ± 0.089 | 0.435 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 40.0 | 48.0 | 67.8 | 94.2 |
| small ResNet + ECA, mean pool | 40.6 | 47.4 | 59.6 | 102.4 |
