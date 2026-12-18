# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.540 ± 0.037 | 0.561 ± 0.064 | 0.520 ± 0.112 | 0.532 ± 0.044 | 0.543 ± 0.025 |
| small ResNet + ECA, mean pool | 0.559 ± 0.014 | 0.557 ± 0.048 | 0.561 ± 0.061 | 0.549 ± 0.019 | 0.552 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 68.4 | 53.6 | 61.4 | 66.6 |
| small ResNet + ECA, mean pool | 68.0 | 54.0 | 56.2 | 71.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.514 ± 0.060 | 0.486 ± 0.070 | 0.528 ± 0.110 | 0.363 ± 0.044 | 0.413 ± 0.039 |
| small ResNet + ECA, mean pool | 0.605 ± 0.028 | 0.402 ± 0.058 | 0.715 ± 0.057 | 0.436 ± 0.037 | 0.416 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 42.8 | 45.2 | 76.4 | 85.6 |
| small ResNet + ECA, mean pool | 35.4 | 52.6 | 46.2 | 115.8 |
