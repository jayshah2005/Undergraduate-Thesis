# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.477 ± 0.124 | 0.415 ± 0.142 | 0.484 ± 0.148 | 0.088 ± 0.026 | 0.143 ± 0.037 |
| small ResNet + CBAM, mean pool | 0.569 ± 0.108 | 0.354 ± 0.173 | 0.594 ± 0.140 | 0.087 ± 0.018 | 0.138 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10.8 | 15.2 | 115.6 | 108.4 |
| small ResNet + CBAM, mean pool | 9.2 | 16.8 | 91.0 | 133.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.474 ± 0.017 | 0.414 ± 0.042 | 0.610 ± 0.060 | 0.705 ± 0.018 | 0.521 ± 0.032 |
| small ResNet + CBAM, mean pool | 0.481 ± 0.019 | 0.423 ± 0.038 | 0.610 ± 0.057 | 0.710 ± 0.023 | 0.529 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 71.6 | 101.4 | 30.0 | 47.0 |
| small ResNet + CBAM, mean pool | 73.2 | 99.8 | 30.0 | 47.0 |
