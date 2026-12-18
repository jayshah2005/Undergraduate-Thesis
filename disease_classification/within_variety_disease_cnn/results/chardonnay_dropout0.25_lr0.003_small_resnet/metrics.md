# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.516 ± 0.055 | 0.611 ± 0.081 | 0.425 ± 0.051 | 0.502 ± 0.049 | 0.551 ± 0.061 |
| small ResNet, mean pool | 0.534 ± 0.027 | 0.548 ± 0.040 | 0.520 ± 0.088 | 0.524 ± 0.032 | 0.534 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 74.6 | 47.4 | 73.6 | 54.4 |
| small ResNet, mean pool | 66.8 | 55.2 | 61.4 | 66.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.586 ± 0.048 | 0.509 ± 0.104 | 0.627 ± 0.117 | 0.435 ± 0.052 | 0.461 ± 0.039 |
| small ResNet, mean pool | 0.622 ± 0.045 | 0.384 ± 0.078 | 0.751 ± 0.109 | 0.471 ± 0.065 | 0.414 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 44.8 | 43.2 | 60.4 | 101.6 |
| small ResNet, mean pool | 33.8 | 54.2 | 40.4 | 121.6 |
