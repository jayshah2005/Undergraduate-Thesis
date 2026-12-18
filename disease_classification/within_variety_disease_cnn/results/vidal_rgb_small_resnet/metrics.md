# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.439 ± 0.097 | 0.454 ± 0.083 | 0.438 ± 0.116 | 0.086 ± 0.011 | 0.144 ± 0.017 |
| small ResNet, mean pool | 0.496 ± 0.145 | 0.408 ± 0.201 | 0.506 ± 0.182 | 0.086 ± 0.021 | 0.140 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 11.8 | 14.2 | 126.0 | 98.0 |
| small ResNet, mean pool | 10.6 | 15.4 | 110.6 | 113.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.491 ± 0.033 | 0.452 ± 0.089 | 0.579 ± 0.097 | 0.708 ± 0.014 | 0.548 ± 0.061 |
| small ResNet, mean pool | 0.469 ± 0.019 | 0.425 ± 0.048 | 0.566 ± 0.089 | 0.690 ± 0.029 | 0.524 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 78.2 | 94.8 | 32.4 | 44.6 |
| small ResNet, mean pool | 73.6 | 99.4 | 33.4 | 43.6 |
