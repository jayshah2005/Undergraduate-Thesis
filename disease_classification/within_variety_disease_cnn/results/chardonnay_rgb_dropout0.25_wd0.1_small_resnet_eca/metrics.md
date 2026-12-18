# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.553 ± 0.019 | 0.502 ± 0.042 | 0.602 ± 0.067 | 0.548 ± 0.026 | 0.522 ± 0.020 |
| small ResNet + ECA, mean pool | 0.554 ± 0.021 | 0.492 ± 0.029 | 0.614 ± 0.051 | 0.550 ± 0.027 | 0.518 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 61.2 | 60.8 | 51.0 | 77.0 |
| small ResNet + ECA, mean pool | 60.0 | 62.0 | 49.4 | 78.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.612 ± 0.036 | 0.541 ± 0.074 | 0.651 ± 0.090 | 0.461 ± 0.032 | 0.494 ± 0.022 |
| small ResNet + ECA, mean pool | 0.606 ± 0.047 | 0.489 ± 0.138 | 0.669 ± 0.129 | 0.450 ± 0.039 | 0.459 ± 0.068 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 47.6 | 40.4 | 56.6 | 105.4 |
| small ResNet + ECA, mean pool | 43.0 | 45.0 | 53.6 | 108.4 |
