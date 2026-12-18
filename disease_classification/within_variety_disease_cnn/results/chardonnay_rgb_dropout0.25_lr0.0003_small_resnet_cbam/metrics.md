# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.563 ± 0.026 | 0.415 ± 0.067 | 0.705 ± 0.055 | 0.573 ± 0.035 | 0.479 ± 0.049 |
| small ResNet + CBAM, mean pool | 0.539 ± 0.056 | 0.423 ± 0.073 | 0.650 ± 0.131 | 0.543 ± 0.063 | 0.471 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 50.6 | 71.4 | 37.8 | 90.2 |
| small ResNet + CBAM, mean pool | 51.6 | 70.4 | 44.8 | 83.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.586 ± 0.022 | 0.332 ± 0.089 | 0.723 ± 0.046 | 0.391 ± 0.044 | 0.356 ± 0.067 |
| small ResNet + CBAM, mean pool | 0.562 ± 0.061 | 0.418 ± 0.087 | 0.641 ± 0.083 | 0.390 ± 0.070 | 0.401 ± 0.072 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 29.2 | 58.8 | 44.8 | 117.2 |
| small ResNet + CBAM, mean pool | 36.8 | 51.2 | 58.2 | 103.8 |
