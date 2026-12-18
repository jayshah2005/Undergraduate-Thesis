# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.482 ± 0.048 | 0.400 ± 0.080 | 0.492 ± 0.060 | 0.083 ± 0.012 | 0.138 ± 0.020 |
| small ResNet + ECA, mean pool | 0.483 ± 0.155 | 0.415 ± 0.185 | 0.491 ± 0.194 | 0.083 ± 0.015 | 0.136 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 10.4 | 15.6 | 113.8 | 110.2 |
| small ResNet + ECA, mean pool | 10.8 | 15.2 | 114.0 | 110.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.462 ± 0.018 | 0.407 ± 0.036 | 0.584 ± 0.036 | 0.687 ± 0.013 | 0.511 ± 0.031 |
| small ResNet + ECA, mean pool | 0.466 ± 0.017 | 0.398 ± 0.022 | 0.621 ± 0.039 | 0.702 ± 0.022 | 0.508 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 70.4 | 102.6 | 32.0 | 45.0 |
| small ResNet + ECA, mean pool | 68.8 | 104.2 | 29.2 | 47.8 |
