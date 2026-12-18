# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.406 ± 0.123 | 0.485 ± 0.120 | 0.397 ± 0.151 | 0.085 ± 0.003 | 0.144 ± 0.008 |
| small ResNet, mean pool | 0.505 ± 0.142 | 0.415 ± 0.145 | 0.515 ± 0.169 | 0.095 ± 0.034 | 0.151 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 12.6 | 13.4 | 135.0 | 89.0 |
| small ResNet, mean pool | 10.8 | 15.2 | 108.6 | 115.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.478 ± 0.057 | 0.436 ± 0.104 | 0.574 ± 0.107 | 0.696 ± 0.043 | 0.531 ± 0.086 |
| small ResNet, mean pool | 0.539 ± 0.031 | 0.511 ± 0.093 | 0.603 ± 0.125 | 0.749 ± 0.040 | 0.601 ± 0.064 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 75.4 | 97.6 | 32.8 | 44.2 |
| small ResNet, mean pool | 88.4 | 84.6 | 30.6 | 46.4 |
