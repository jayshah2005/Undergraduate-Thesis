# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.534 ± 0.044 | 0.495 ± 0.106 | 0.570 ± 0.118 | 0.527 ± 0.056 | 0.505 ± 0.065 |
| small ResNet, mean pool | 0.547 ± 0.033 | 0.502 ± 0.069 | 0.591 ± 0.065 | 0.539 ± 0.036 | 0.518 ± 0.049 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 60.4 | 61.6 | 55.0 | 73.0 |
| small ResNet, mean pool | 61.2 | 60.8 | 52.4 | 75.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.563 ± 0.076 | 0.414 ± 0.089 | 0.644 ± 0.162 | 0.403 ± 0.058 | 0.399 ± 0.024 |
| small ResNet, mean pool | 0.523 ± 0.067 | 0.473 ± 0.071 | 0.551 ± 0.140 | 0.372 ± 0.046 | 0.411 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 36.4 | 51.6 | 57.6 | 104.4 |
| small ResNet, mean pool | 41.6 | 46.4 | 72.8 | 89.2 |
