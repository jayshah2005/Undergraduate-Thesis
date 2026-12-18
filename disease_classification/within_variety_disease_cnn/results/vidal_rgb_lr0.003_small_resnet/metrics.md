# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.469 ± 0.052 | 0.446 ± 0.044 | 0.471 ± 0.055 | 0.090 ± 0.014 | 0.150 ± 0.021 |
| small ResNet, mean pool | 0.440 ± 0.098 | 0.354 ± 0.164 | 0.450 ± 0.126 | 0.067 ± 0.019 | 0.112 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 11.6 | 14.4 | 118.4 | 105.6 |
| small ResNet, mean pool | 9.2 | 16.8 | 123.2 | 100.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.466 ± 0.046 | 0.403 ± 0.073 | 0.605 ± 0.070 | 0.696 ± 0.040 | 0.508 ± 0.063 |
| small ResNet, mean pool | 0.482 ± 0.036 | 0.422 ± 0.060 | 0.616 ± 0.052 | 0.711 ± 0.025 | 0.528 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 69.8 | 103.2 | 30.4 | 46.6 |
| small ResNet, mean pool | 73.0 | 100.0 | 29.6 | 47.4 |
