# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.403 ± 0.057 | 0.469 ± 0.032 | 0.396 ± 0.061 | 0.083 ± 0.012 | 0.142 ± 0.019 |
| small ResNet, mean pool | 0.434 ± 0.087 | 0.362 ± 0.150 | 0.443 ± 0.114 | 0.068 ± 0.016 | 0.114 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 12.2 | 13.8 | 135.4 | 88.6 |
| small ResNet, mean pool | 9.4 | 16.6 | 124.8 | 99.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.483 ± 0.036 | 0.452 ± 0.053 | 0.553 ± 0.044 | 0.694 ± 0.026 | 0.546 ± 0.045 |
| small ResNet, mean pool | 0.500 ± 0.038 | 0.451 ± 0.053 | 0.610 ± 0.021 | 0.721 ± 0.027 | 0.554 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 78.2 | 94.8 | 34.4 | 42.6 |
| small ResNet, mean pool | 78.0 | 95.0 | 30.0 | 47.0 |
