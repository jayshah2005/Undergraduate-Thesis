# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.551 ± 0.026 | 0.485 ± 0.121 | 0.614 ± 0.111 | 0.546 ± 0.034 | 0.507 ± 0.070 |
| small ResNet + ECA, mean pool | 0.556 ± 0.029 | 0.536 ± 0.082 | 0.575 ± 0.122 | 0.551 ± 0.033 | 0.539 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 59.2 | 62.8 | 49.4 | 78.6 |
| small ResNet + ECA, mean pool | 65.4 | 56.6 | 54.4 | 73.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.537 ± 0.095 | 0.455 ± 0.141 | 0.581 ± 0.216 | 0.399 ± 0.088 | 0.403 ± 0.042 |
| small ResNet + ECA, mean pool | 0.574 ± 0.100 | 0.461 ± 0.075 | 0.635 ± 0.178 | 0.429 ± 0.094 | 0.435 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 40.0 | 48.0 | 67.8 | 94.2 |
| small ResNet + ECA, mean pool | 40.6 | 47.4 | 59.2 | 102.8 |
