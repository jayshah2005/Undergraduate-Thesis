# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.573 ± 0.019 | 0.585 ± 0.109 | 0.563 ± 0.071 | 0.503 ± 0.020 | 0.538 ± 0.053 |
| small ResNet + CBAM, mean pool | 0.544 ± 0.054 | 0.613 ± 0.105 | 0.491 ± 0.123 | 0.481 ± 0.044 | 0.535 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 62.6 | 44.4 | 61.6 | 79.4 |
| small ResNet + CBAM, mean pool | 65.6 | 41.4 | 71.8 | 69.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.520 ± 0.019 | 0.499 ± 0.063 | 0.545 ± 0.084 | 0.569 ± 0.023 | 0.530 ± 0.036 |
| small ResNet + CBAM, mean pool | 0.506 ± 0.008 | 0.439 ± 0.048 | 0.588 ± 0.061 | 0.560 ± 0.013 | 0.491 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 67.4 | 67.6 | 51.4 | 61.6 |
| small ResNet + CBAM, mean pool | 59.2 | 75.8 | 46.6 | 66.4 |
