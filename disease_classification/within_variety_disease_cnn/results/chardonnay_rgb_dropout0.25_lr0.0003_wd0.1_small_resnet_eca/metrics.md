# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.570 ± 0.025 | 0.457 ± 0.073 | 0.678 ± 0.053 | 0.576 ± 0.031 | 0.507 ± 0.050 |
| small ResNet + ECA, mean pool | 0.556 ± 0.026 | 0.418 ± 0.113 | 0.688 ± 0.075 | 0.558 ± 0.031 | 0.473 ± 0.077 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 55.8 | 66.2 | 41.2 | 86.8 |
| small ResNet + ECA, mean pool | 51.0 | 71.0 | 40.0 | 88.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.626 ± 0.021 | 0.432 ± 0.050 | 0.731 ± 0.054 | 0.469 ± 0.028 | 0.447 ± 0.022 |
| small ResNet + ECA, mean pool | 0.592 ± 0.053 | 0.502 ± 0.063 | 0.641 ± 0.099 | 0.437 ± 0.050 | 0.465 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 38.0 | 50.0 | 43.6 | 118.4 |
| small ResNet + ECA, mean pool | 44.2 | 43.8 | 58.2 | 103.8 |
