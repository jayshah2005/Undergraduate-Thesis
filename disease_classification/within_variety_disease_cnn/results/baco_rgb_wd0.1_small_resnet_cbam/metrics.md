# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.477 ± 0.047 | 0.508 ± 0.215 | 0.452 ± 0.217 | 0.416 ± 0.038 | 0.438 ± 0.103 |
| small ResNet + CBAM, mean pool | 0.519 ± 0.022 | 0.331 ± 0.180 | 0.661 ± 0.163 | 0.420 ± 0.038 | 0.354 ± 0.105 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 54.4 | 52.6 | 77.2 | 63.8 |
| small ResNet + CBAM, mean pool | 35.4 | 71.6 | 47.8 | 93.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.505 ± 0.021 | 0.412 ± 0.104 | 0.616 ± 0.086 | 0.560 ± 0.018 | 0.470 ± 0.069 |
| small ResNet + CBAM, mean pool | 0.503 ± 0.023 | 0.401 ± 0.110 | 0.625 ± 0.114 | 0.562 ± 0.028 | 0.462 ± 0.072 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 55.6 | 79.4 | 43.4 | 69.6 |
| small ResNet + CBAM, mean pool | 54.2 | 80.8 | 42.4 | 70.6 |
