# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.508 ± 0.112 | 0.431 ± 0.123 | 0.517 ± 0.138 | 0.094 ± 0.011 | 0.153 ± 0.018 |
| small ResNet + CBAM, mean pool | 0.574 ± 0.098 | 0.400 ± 0.182 | 0.594 ± 0.128 | 0.098 ± 0.024 | 0.155 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 11.2 | 14.8 | 108.2 | 115.8 |
| small ResNet + CBAM, mean pool | 10.4 | 15.6 | 91.0 | 133.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.474 ± 0.015 | 0.401 ± 0.030 | 0.636 ± 0.030 | 0.713 ± 0.012 | 0.513 ± 0.025 |
| small ResNet + CBAM, mean pool | 0.478 ± 0.012 | 0.415 ± 0.037 | 0.618 ± 0.065 | 0.711 ± 0.020 | 0.523 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 69.4 | 103.6 | 28.0 | 49.0 |
| small ResNet + CBAM, mean pool | 71.8 | 101.2 | 29.4 | 47.6 |
