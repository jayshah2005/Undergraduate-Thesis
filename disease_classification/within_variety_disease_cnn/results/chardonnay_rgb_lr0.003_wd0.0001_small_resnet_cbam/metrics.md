# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.546 ± 0.023 | 0.366 ± 0.150 | 0.717 ± 0.124 | 0.554 ± 0.042 | 0.428 ± 0.095 |
| small ResNet + CBAM, mean pool | 0.541 ± 0.027 | 0.444 ± 0.083 | 0.633 ± 0.103 | 0.539 ± 0.034 | 0.482 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 44.6 | 77.4 | 36.2 | 91.8 |
| small ResNet + CBAM, mean pool | 54.2 | 67.8 | 47.0 | 81.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.618 ± 0.023 | 0.448 ± 0.060 | 0.710 ± 0.040 | 0.456 ± 0.033 | 0.451 ± 0.043 |
| small ResNet + CBAM, mean pool | 0.633 ± 0.025 | 0.457 ± 0.072 | 0.728 ± 0.074 | 0.484 ± 0.041 | 0.465 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 39.4 | 48.6 | 47.0 | 115.0 |
| small ResNet + CBAM, mean pool | 40.2 | 47.8 | 44.0 | 118.0 |
