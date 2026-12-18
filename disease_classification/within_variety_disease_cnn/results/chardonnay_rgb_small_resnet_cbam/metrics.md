# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.555 ± 0.022 | 0.374 ± 0.083 | 0.728 ± 0.079 | 0.571 ± 0.035 | 0.446 ± 0.061 |
| small ResNet + CBAM, mean pool | 0.561 ± 0.022 | 0.449 ± 0.095 | 0.667 ± 0.054 | 0.560 ± 0.021 | 0.495 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 45.6 | 76.4 | 34.8 | 93.2 |
| small ResNet + CBAM, mean pool | 54.8 | 67.2 | 42.6 | 85.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.624 ± 0.041 | 0.461 ± 0.076 | 0.712 ± 0.081 | 0.471 ± 0.047 | 0.462 ± 0.049 |
| small ResNet + CBAM, mean pool | 0.622 ± 0.011 | 0.389 ± 0.086 | 0.748 ± 0.050 | 0.455 ± 0.017 | 0.416 ± 0.056 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 40.6 | 47.4 | 46.6 | 115.4 |
| small ResNet + CBAM, mean pool | 34.2 | 53.8 | 40.8 | 121.2 |
