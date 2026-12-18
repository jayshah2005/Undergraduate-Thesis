# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.549 ± 0.016 | 0.548 ± 0.085 | 0.550 ± 0.094 | 0.539 ± 0.024 | 0.540 ± 0.036 |
| small ResNet + CBAM, mean pool | 0.548 ± 0.041 | 0.564 ± 0.063 | 0.533 ± 0.106 | 0.539 ± 0.046 | 0.549 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66.8 | 55.2 | 57.6 | 70.4 |
| small ResNet + CBAM, mean pool | 68.8 | 53.2 | 59.8 | 68.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.544 ± 0.019 | 0.509 ± 0.059 | 0.563 ± 0.053 | 0.388 ± 0.014 | 0.439 ± 0.027 |
| small ResNet + CBAM, mean pool | 0.594 ± 0.073 | 0.473 ± 0.092 | 0.659 ± 0.152 | 0.448 ± 0.075 | 0.450 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 44.8 | 43.2 | 70.8 | 91.2 |
| small ResNet + CBAM, mean pool | 41.6 | 46.4 | 55.2 | 106.8 |
