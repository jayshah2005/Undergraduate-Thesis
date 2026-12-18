# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.535 ± 0.032 | 0.237 ± 0.167 | 0.762 ± 0.157 | 0.402 ± 0.081 | 0.276 ± 0.166 |
| small ResNet + CBAM, mean pool | 0.506 ± 0.019 | 0.456 ± 0.279 | 0.543 ± 0.218 | 0.364 ± 0.170 | 0.396 ± 0.220 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 25.4 | 81.6 | 33.6 | 107.4 |
| small ResNet + CBAM, mean pool | 48.8 | 58.2 | 64.4 | 76.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.503 ± 0.036 | 0.361 ± 0.091 | 0.673 ± 0.053 | 0.566 ± 0.035 | 0.438 ± 0.073 |
| small ResNet + CBAM, mean pool | 0.509 ± 0.032 | 0.406 ± 0.081 | 0.632 ± 0.100 | 0.571 ± 0.048 | 0.471 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 48.8 | 86.2 | 37.0 | 76.0 |
| small ResNet + CBAM, mean pool | 54.8 | 80.2 | 41.6 | 71.4 |
