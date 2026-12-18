# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.533 ± 0.176 | 0.400 ± 0.171 | 0.548 ± 0.215 | 0.095 ± 0.010 | 0.149 ± 0.018 |
| small ResNet + ECA, mean pool | 0.378 ± 0.020 | 0.600 ± 0.117 | 0.353 ± 0.032 | 0.097 ± 0.015 | 0.166 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 10.4 | 15.6 | 101.2 | 122.8 |
| small ResNet + ECA, mean pool | 15.6 | 10.4 | 145.0 | 79.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.472 ± 0.033 | 0.436 ± 0.097 | 0.553 ± 0.119 | 0.688 ± 0.016 | 0.528 ± 0.073 |
| small ResNet + ECA, mean pool | 0.523 ± 0.032 | 0.481 ± 0.071 | 0.618 ± 0.103 | 0.742 ± 0.033 | 0.580 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 75.4 | 97.6 | 34.4 | 42.6 |
| small ResNet + ECA, mean pool | 83.2 | 89.8 | 29.4 | 47.6 |
