# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.541 ± 0.031 | 0.513 ± 0.083 | 0.567 ± 0.114 | 0.535 ± 0.036 | 0.519 ± 0.041 |
| small ResNet, mean pool | 0.577 ± 0.028 | 0.593 ± 0.028 | 0.561 ± 0.042 | 0.564 ± 0.029 | 0.578 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 62.6 | 59.4 | 55.4 | 72.6 |
| small ResNet, mean pool | 72.4 | 49.6 | 56.2 | 71.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.618 ± 0.032 | 0.409 ± 0.093 | 0.732 ± 0.098 | 0.462 ± 0.043 | 0.426 ± 0.036 |
| small ResNet, mean pool | 0.571 ± 0.029 | 0.368 ± 0.063 | 0.681 ± 0.071 | 0.388 ± 0.026 | 0.375 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 36.0 | 52.0 | 43.4 | 118.6 |
| small ResNet, mean pool | 32.4 | 55.6 | 51.6 | 110.4 |
