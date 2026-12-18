# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.549 ± 0.033 | 0.392 ± 0.078 | 0.698 ± 0.044 | 0.551 ± 0.041 | 0.456 ± 0.065 |
| small ResNet + CBAM, mean pool | 0.552 ± 0.033 | 0.431 ± 0.111 | 0.667 ± 0.071 | 0.549 ± 0.040 | 0.478 ± 0.084 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 47.8 | 74.2 | 38.6 | 89.4 |
| small ResNet + CBAM, mean pool | 52.6 | 69.4 | 42.6 | 85.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.629 ± 0.018 | 0.466 ± 0.061 | 0.717 ± 0.034 | 0.472 ± 0.026 | 0.468 ± 0.041 |
| small ResNet + CBAM, mean pool | 0.618 ± 0.011 | 0.393 ± 0.103 | 0.740 ± 0.062 | 0.450 ± 0.018 | 0.414 ± 0.063 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 41.0 | 47.0 | 45.8 | 116.2 |
| small ResNet + CBAM, mean pool | 34.6 | 53.4 | 42.2 | 119.8 |
