# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.540 ± 0.019 | 0.425 ± 0.051 | 0.650 ± 0.076 | 0.540 ± 0.032 | 0.473 ± 0.026 |
| small ResNet + CBAM, mean pool | 0.546 ± 0.020 | 0.434 ± 0.115 | 0.652 ± 0.125 | 0.548 ± 0.031 | 0.476 ± 0.064 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 51.8 | 70.2 | 44.8 | 83.2 |
| small ResNet + CBAM, mean pool | 53.0 | 69.0 | 44.6 | 83.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.605 ± 0.040 | 0.348 ± 0.081 | 0.744 ± 0.039 | 0.423 ± 0.070 | 0.381 ± 0.074 |
| small ResNet + CBAM, mean pool | 0.559 ± 0.049 | 0.434 ± 0.104 | 0.627 ± 0.088 | 0.388 ± 0.058 | 0.407 ± 0.068 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 30.6 | 57.4 | 41.4 | 120.6 |
| small ResNet + CBAM, mean pool | 38.2 | 49.8 | 60.4 | 101.6 |
