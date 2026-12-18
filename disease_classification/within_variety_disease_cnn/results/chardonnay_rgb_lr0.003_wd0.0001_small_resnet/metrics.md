# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.536 ± 0.023 | 0.393 ± 0.086 | 0.672 ± 0.060 | 0.531 ± 0.031 | 0.449 ± 0.065 |
| small ResNet, mean pool | 0.547 ± 0.010 | 0.516 ± 0.068 | 0.577 ± 0.064 | 0.538 ± 0.012 | 0.525 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 48.0 | 74.0 | 42.0 | 86.0 |
| small ResNet, mean pool | 63.0 | 59.0 | 54.2 | 73.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.620 ± 0.029 | 0.509 ± 0.086 | 0.680 ± 0.084 | 0.469 ± 0.036 | 0.483 ± 0.033 |
| small ResNet, mean pool | 0.606 ± 0.039 | 0.473 ± 0.094 | 0.679 ± 0.109 | 0.451 ± 0.033 | 0.455 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 44.8 | 43.2 | 51.8 | 110.2 |
| small ResNet, mean pool | 41.6 | 46.4 | 52.0 | 110.0 |
