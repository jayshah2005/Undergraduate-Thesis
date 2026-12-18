# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.613 ± 0.035 | 0.231 ± 0.047 | 0.657 ± 0.038 | 0.073 ± 0.017 | 0.111 ± 0.025 |
| small ResNet + ECA, mean pool | 0.525 ± 0.102 | 0.423 ± 0.170 | 0.537 ± 0.130 | 0.094 ± 0.019 | 0.152 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 6.0 | 20.0 | 76.8 | 147.2 |
| small ResNet + ECA, mean pool | 11.0 | 15.0 | 103.8 | 120.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.462 ± 0.009 | 0.427 ± 0.040 | 0.540 ± 0.095 | 0.678 ± 0.027 | 0.522 ± 0.024 |
| small ResNet + ECA, mean pool | 0.451 ± 0.016 | 0.346 ± 0.055 | 0.688 ± 0.097 | 0.718 ± 0.034 | 0.464 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 73.8 | 99.2 | 35.4 | 41.6 |
| small ResNet + ECA, mean pool | 59.8 | 113.2 | 24.0 | 53.0 |
