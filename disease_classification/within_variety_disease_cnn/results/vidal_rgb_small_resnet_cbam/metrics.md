# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.567 ± 0.172 | 0.369 ± 0.235 | 0.590 ± 0.219 | 0.090 ± 0.013 | 0.140 ± 0.034 |
| small ResNet + CBAM, mean pool | 0.624 ± 0.103 | 0.292 ± 0.135 | 0.662 ± 0.128 | 0.089 ± 0.020 | 0.134 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 9.6 | 16.4 | 91.8 | 132.2 |
| small ResNet + CBAM, mean pool | 7.6 | 18.4 | 75.6 | 148.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.478 ± 0.009 | 0.413 ± 0.044 | 0.626 ± 0.073 | 0.714 ± 0.018 | 0.522 ± 0.030 |
| small ResNet + CBAM, mean pool | 0.474 ± 0.015 | 0.406 ± 0.059 | 0.629 ± 0.096 | 0.713 ± 0.024 | 0.514 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 71.4 | 101.6 | 28.8 | 48.2 |
| small ResNet + CBAM, mean pool | 70.2 | 102.8 | 28.6 | 48.4 |
