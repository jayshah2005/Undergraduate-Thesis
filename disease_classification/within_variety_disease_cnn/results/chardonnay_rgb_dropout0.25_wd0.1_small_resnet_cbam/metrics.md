# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.558 ± 0.023 | 0.418 ± 0.076 | 0.691 ± 0.062 | 0.564 ± 0.031 | 0.477 ± 0.055 |
| small ResNet + CBAM, mean pool | 0.551 ± 0.032 | 0.482 ± 0.055 | 0.617 ± 0.041 | 0.545 ± 0.037 | 0.511 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 51.0 | 71.0 | 39.6 | 88.4 |
| small ResNet + CBAM, mean pool | 58.8 | 63.2 | 49.0 | 79.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.603 ± 0.015 | 0.468 ± 0.099 | 0.677 ± 0.068 | 0.440 ± 0.015 | 0.450 ± 0.048 |
| small ResNet + CBAM, mean pool | 0.617 ± 0.010 | 0.436 ± 0.121 | 0.715 ± 0.071 | 0.452 ± 0.019 | 0.438 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 41.2 | 46.8 | 52.4 | 109.6 |
| small ResNet + CBAM, mean pool | 38.4 | 49.6 | 46.2 | 115.8 |
