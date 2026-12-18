# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.489 ± 0.079 | 0.469 ± 0.145 | 0.491 ± 0.094 | 0.097 ± 0.025 | 0.160 ± 0.040 |
| small ResNet, mean pool | 0.420 ± 0.134 | 0.438 ± 0.145 | 0.418 ± 0.166 | 0.079 ± 0.006 | 0.132 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 12.2 | 13.8 | 114.0 | 110.0 |
| small ResNet, mean pool | 11.4 | 14.6 | 130.4 | 93.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.478 ± 0.020 | 0.453 ± 0.064 | 0.532 ± 0.079 | 0.686 ± 0.009 | 0.543 ± 0.045 |
| small ResNet, mean pool | 0.485 ± 0.032 | 0.454 ± 0.036 | 0.553 ± 0.065 | 0.696 ± 0.035 | 0.549 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 78.4 | 94.6 | 36.0 | 41.0 |
| small ResNet, mean pool | 78.6 | 94.4 | 34.4 | 42.6 |
