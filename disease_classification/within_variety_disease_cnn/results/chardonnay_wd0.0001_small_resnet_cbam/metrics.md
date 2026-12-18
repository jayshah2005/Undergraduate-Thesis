# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.545 ± 0.026 | 0.579 ± 0.097 | 0.512 ± 0.125 | 0.535 ± 0.032 | 0.551 ± 0.036 |
| small ResNet + CBAM, mean pool | 0.553 ± 0.014 | 0.544 ± 0.104 | 0.561 ± 0.117 | 0.545 ± 0.020 | 0.539 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 70.6 | 51.4 | 62.4 | 65.6 |
| small ResNet + CBAM, mean pool | 66.4 | 55.6 | 56.2 | 71.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.558 ± 0.072 | 0.409 ± 0.116 | 0.638 ± 0.156 | 0.393 ± 0.053 | 0.388 ± 0.065 |
| small ResNet + CBAM, mean pool | 0.571 ± 0.073 | 0.480 ± 0.050 | 0.621 ± 0.134 | 0.420 ± 0.065 | 0.442 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 36.0 | 52.0 | 58.6 | 103.4 |
| small ResNet + CBAM, mean pool | 42.2 | 45.8 | 61.4 | 100.6 |
