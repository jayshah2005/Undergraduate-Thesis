# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.454 ± 0.050 | 0.477 ± 0.064 | 0.451 ± 0.059 | 0.092 ± 0.011 | 0.154 ± 0.018 |
| small ResNet, mean pool | 0.490 ± 0.141 | 0.346 ± 0.182 | 0.506 ± 0.178 | 0.071 ± 0.014 | 0.116 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 12.4 | 13.6 | 123.0 | 101.0 |
| small ResNet, mean pool | 9.0 | 17.0 | 110.6 | 113.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.470 ± 0.011 | 0.394 ± 0.037 | 0.639 ± 0.073 | 0.713 ± 0.027 | 0.506 ± 0.026 |
| small ResNet, mean pool | 0.479 ± 0.032 | 0.422 ± 0.051 | 0.608 ± 0.032 | 0.706 ± 0.021 | 0.527 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 68.2 | 104.8 | 27.8 | 49.2 |
| small ResNet, mean pool | 73.0 | 100.0 | 30.2 | 46.8 |
