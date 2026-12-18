# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.551 ± 0.034 | 0.482 ± 0.052 | 0.617 ± 0.089 | 0.550 ± 0.045 | 0.511 ± 0.029 |
| small ResNet, mean pool | 0.569 ± 0.021 | 0.518 ± 0.073 | 0.617 ± 0.058 | 0.563 ± 0.022 | 0.538 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58.8 | 63.2 | 49.0 | 79.0 |
| small ResNet, mean pool | 63.2 | 58.8 | 49.0 | 79.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.601 ± 0.027 | 0.461 ± 0.107 | 0.677 ± 0.088 | 0.438 ± 0.024 | 0.444 ± 0.055 |
| small ResNet, mean pool | 0.626 ± 0.022 | 0.543 ± 0.083 | 0.670 ± 0.069 | 0.474 ± 0.023 | 0.503 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 40.6 | 47.4 | 52.4 | 109.6 |
| small ResNet, mean pool | 47.8 | 40.2 | 53.4 | 108.6 |
