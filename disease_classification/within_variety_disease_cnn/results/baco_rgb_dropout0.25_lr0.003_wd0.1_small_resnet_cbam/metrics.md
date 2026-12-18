# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.529 ± 0.052 | 0.521 ± 0.134 | 0.535 ± 0.160 | 0.466 ± 0.048 | 0.484 ± 0.055 |
| small ResNet + CBAM, mean pool | 0.519 ± 0.032 | 0.340 ± 0.264 | 0.654 ± 0.231 | 0.418 ± 0.031 | 0.338 ± 0.163 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 55.8 | 51.2 | 65.6 | 75.4 |
| small ResNet + CBAM, mean pool | 36.4 | 70.6 | 48.8 | 92.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.519 ± 0.013 | 0.476 ± 0.096 | 0.572 ± 0.136 | 0.576 ± 0.031 | 0.514 ± 0.048 |
| small ResNet + CBAM, mean pool | 0.517 ± 0.033 | 0.479 ± 0.135 | 0.563 ± 0.106 | 0.564 ± 0.025 | 0.511 ± 0.087 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 64.2 | 70.8 | 48.4 | 64.6 |
| small ResNet + CBAM, mean pool | 64.6 | 70.4 | 49.4 | 63.6 |
