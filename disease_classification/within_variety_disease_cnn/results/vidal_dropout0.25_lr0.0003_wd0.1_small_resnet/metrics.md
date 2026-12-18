# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.487 ± 0.115 | 0.415 ± 0.134 | 0.496 ± 0.142 | 0.087 ± 0.013 | 0.143 ± 0.023 |
| small ResNet, mean pool | 0.527 ± 0.072 | 0.408 ± 0.126 | 0.541 ± 0.077 | 0.095 ± 0.033 | 0.154 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 10.8 | 15.2 | 113.0 | 111.0 |
| small ResNet, mean pool | 10.6 | 15.4 | 102.8 | 121.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.492 ± 0.039 | 0.457 ± 0.064 | 0.571 ± 0.071 | 0.705 ± 0.035 | 0.553 ± 0.052 |
| small ResNet, mean pool | 0.490 ± 0.038 | 0.451 ± 0.075 | 0.577 ± 0.055 | 0.704 ± 0.019 | 0.547 ± 0.063 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 79.0 | 94.0 | 33.0 | 44.0 |
| small ResNet, mean pool | 78.0 | 95.0 | 32.6 | 44.4 |
