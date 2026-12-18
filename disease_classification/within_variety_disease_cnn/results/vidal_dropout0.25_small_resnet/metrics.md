# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.483 ± 0.096 | 0.485 ± 0.129 | 0.483 ± 0.117 | 0.099 ± 0.017 | 0.163 ± 0.027 |
| small ResNet, mean pool | 0.425 ± 0.082 | 0.438 ± 0.107 | 0.423 ± 0.102 | 0.081 ± 0.010 | 0.136 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 12.6 | 13.4 | 115.8 | 108.2 |
| small ResNet, mean pool | 11.4 | 14.6 | 129.2 | 94.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.471 ± 0.047 | 0.407 ± 0.149 | 0.616 ± 0.189 | 0.722 ± 0.064 | 0.501 ± 0.130 |
| small ResNet, mean pool | 0.517 ± 0.044 | 0.514 ± 0.080 | 0.522 ± 0.068 | 0.706 ± 0.026 | 0.593 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 70.4 | 102.6 | 29.6 | 47.4 |
| small ResNet, mean pool | 89.0 | 84.0 | 36.8 | 40.2 |
