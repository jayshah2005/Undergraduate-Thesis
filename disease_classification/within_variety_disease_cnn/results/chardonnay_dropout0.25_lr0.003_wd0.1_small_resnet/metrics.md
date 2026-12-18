# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.537 ± 0.030 | 0.577 ± 0.085 | 0.498 ± 0.042 | 0.521 ± 0.030 | 0.546 ± 0.055 |
| small ResNet, mean pool | 0.540 ± 0.019 | 0.521 ± 0.047 | 0.558 ± 0.055 | 0.530 ± 0.021 | 0.525 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 70.4 | 51.6 | 64.2 | 63.8 |
| small ResNet, mean pool | 63.6 | 58.4 | 56.6 | 71.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.602 ± 0.064 | 0.525 ± 0.105 | 0.643 ± 0.107 | 0.452 ± 0.073 | 0.480 ± 0.063 |
| small ResNet, mean pool | 0.566 ± 0.097 | 0.448 ± 0.121 | 0.631 ± 0.207 | 0.422 ± 0.082 | 0.419 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 46.2 | 41.8 | 57.8 | 104.2 |
| small ResNet, mean pool | 39.4 | 48.6 | 59.8 | 102.2 |
