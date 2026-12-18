# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.575 ± 0.029 | 0.563 ± 0.075 | 0.584 ± 0.077 | 0.508 ± 0.028 | 0.532 ± 0.037 |
| small ResNet + CBAM, mean pool | 0.544 ± 0.052 | 0.615 ± 0.082 | 0.491 ± 0.077 | 0.479 ± 0.043 | 0.537 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 60.2 | 46.8 | 58.6 | 82.4 |
| small ResNet + CBAM, mean pool | 65.8 | 41.2 | 71.8 | 69.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.515 ± 0.014 | 0.393 ± 0.054 | 0.662 ± 0.070 | 0.584 ± 0.028 | 0.467 ± 0.035 |
| small ResNet + CBAM, mean pool | 0.494 ± 0.021 | 0.447 ± 0.121 | 0.549 ± 0.122 | 0.542 ± 0.025 | 0.484 ± 0.072 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 53.0 | 82.0 | 38.2 | 74.8 |
| small ResNet + CBAM, mean pool | 60.4 | 74.6 | 51.0 | 62.0 |
