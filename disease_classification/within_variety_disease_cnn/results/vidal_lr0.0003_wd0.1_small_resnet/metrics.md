# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.347 ± 0.064 | 0.577 ± 0.027 | 0.321 ± 0.074 | 0.090 ± 0.006 | 0.156 ± 0.009 |
| small ResNet, mean pool | 0.478 ± 0.082 | 0.469 ± 0.079 | 0.479 ± 0.092 | 0.096 ± 0.022 | 0.159 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 15.0 | 11.0 | 152.2 | 71.8 |
| small ResNet, mean pool | 12.2 | 13.8 | 116.8 | 107.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.477 ± 0.048 | 0.429 ± 0.105 | 0.584 ± 0.093 | 0.697 ± 0.028 | 0.526 ± 0.083 |
| small ResNet, mean pool | 0.485 ± 0.043 | 0.475 ± 0.086 | 0.506 ± 0.072 | 0.682 ± 0.022 | 0.557 ± 0.068 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 74.2 | 98.8 | 32.0 | 45.0 |
| small ResNet, mean pool | 82.2 | 90.8 | 38.0 | 39.0 |
