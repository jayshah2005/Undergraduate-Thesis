# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.445 ± 0.107 | 0.431 ± 0.175 | 0.446 ± 0.139 | 0.080 ± 0.019 | 0.134 ± 0.035 |
| small ResNet, mean pool | 0.471 ± 0.094 | 0.423 ± 0.146 | 0.477 ± 0.121 | 0.084 ± 0.015 | 0.139 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 11.2 | 14.8 | 124.0 | 100.0 |
| small ResNet, mean pool | 11.0 | 15.0 | 117.2 | 106.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.526 ± 0.035 | 0.508 ± 0.056 | 0.569 ± 0.025 | 0.724 ± 0.019 | 0.596 ± 0.046 |
| small ResNet, mean pool | 0.485 ± 0.013 | 0.447 ± 0.033 | 0.569 ± 0.041 | 0.700 ± 0.010 | 0.545 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 87.8 | 85.2 | 33.2 | 43.8 |
| small ResNet, mean pool | 77.4 | 95.6 | 33.2 | 43.8 |
