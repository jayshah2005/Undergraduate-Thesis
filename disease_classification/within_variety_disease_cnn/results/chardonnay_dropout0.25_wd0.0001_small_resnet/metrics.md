# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.542 ± 0.039 | 0.549 ± 0.058 | 0.536 ± 0.112 | 0.535 ± 0.050 | 0.539 ± 0.025 |
| small ResNet, mean pool | 0.535 ± 0.022 | 0.541 ± 0.088 | 0.530 ± 0.083 | 0.524 ± 0.022 | 0.529 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 67.0 | 55.0 | 59.4 | 68.6 |
| small ResNet, mean pool | 66.0 | 56.0 | 60.2 | 67.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.595 ± 0.059 | 0.436 ± 0.071 | 0.681 ± 0.126 | 0.440 ± 0.059 | 0.431 ± 0.020 |
| small ResNet, mean pool | 0.522 ± 0.055 | 0.505 ± 0.084 | 0.532 ± 0.128 | 0.373 ± 0.023 | 0.425 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 38.4 | 49.6 | 51.6 | 110.4 |
| small ResNet, mean pool | 44.4 | 43.6 | 75.8 | 86.2 |
