# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.500 ± 0.061 | 0.351 ± 0.200 | 0.613 ± 0.229 | 0.424 ± 0.070 | 0.350 ± 0.136 |
| small ResNet + CBAM, mean pool | 0.498 ± 0.033 | 0.415 ± 0.152 | 0.562 ± 0.151 | 0.418 ± 0.035 | 0.407 ± 0.072 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 37.6 | 69.4 | 54.6 | 86.4 |
| small ResNet + CBAM, mean pool | 44.4 | 62.6 | 61.8 | 79.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.508 ± 0.025 | 0.474 ± 0.139 | 0.549 ± 0.123 | 0.556 ± 0.019 | 0.504 ± 0.082 |
| small ResNet + CBAM, mean pool | 0.502 ± 0.021 | 0.455 ± 0.118 | 0.558 ± 0.118 | 0.551 ± 0.024 | 0.492 ± 0.072 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 64.0 | 71.0 | 51.0 | 62.0 |
| small ResNet + CBAM, mean pool | 61.4 | 73.6 | 50.0 | 63.0 |
