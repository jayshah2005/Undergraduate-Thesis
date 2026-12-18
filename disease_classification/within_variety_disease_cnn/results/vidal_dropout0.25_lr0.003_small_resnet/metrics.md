# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.396 ± 0.118 | 0.438 ± 0.155 | 0.391 ± 0.149 | 0.076 ± 0.009 | 0.128 ± 0.019 |
| small ResNet, mean pool | 0.445 ± 0.131 | 0.477 ± 0.140 | 0.441 ± 0.162 | 0.090 ± 0.008 | 0.150 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 11.4 | 14.6 | 136.4 | 87.6 |
| small ResNet, mean pool | 12.4 | 13.6 | 125.2 | 98.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.478 ± 0.053 | 0.422 ± 0.129 | 0.603 ± 0.135 | 0.709 ± 0.032 | 0.518 ± 0.108 |
| small ResNet, mean pool | 0.542 ± 0.024 | 0.545 ± 0.052 | 0.535 ± 0.066 | 0.725 ± 0.018 | 0.621 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 73.0 | 100.0 | 30.6 | 46.4 |
| small ResNet, mean pool | 94.2 | 78.8 | 35.8 | 41.2 |
