# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.560 ± 0.028 | 0.416 ± 0.072 | 0.697 ± 0.037 | 0.565 ± 0.033 | 0.478 ± 0.056 |
| small ResNet + CBAM, mean pool | 0.539 ± 0.033 | 0.410 ± 0.090 | 0.662 ± 0.119 | 0.544 ± 0.048 | 0.460 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 50.8 | 71.2 | 38.8 | 89.2 |
| small ResNet + CBAM, mean pool | 50.0 | 72.0 | 43.2 | 84.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.586 ± 0.030 | 0.339 ± 0.086 | 0.721 ± 0.050 | 0.395 ± 0.049 | 0.362 ± 0.068 |
| small ResNet + CBAM, mean pool | 0.572 ± 0.060 | 0.416 ± 0.093 | 0.657 ± 0.090 | 0.400 ± 0.070 | 0.405 ± 0.072 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 29.8 | 58.2 | 45.2 | 116.8 |
| small ResNet + CBAM, mean pool | 36.6 | 51.4 | 55.6 | 106.4 |
