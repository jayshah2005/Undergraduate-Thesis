# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.354 ± 0.082 | 0.531 ± 0.096 | 0.333 ± 0.100 | 0.085 ± 0.011 | 0.146 ± 0.018 |
| small ResNet + CBAM, mean pool | 0.357 ± 0.088 | 0.554 ± 0.111 | 0.334 ± 0.109 | 0.088 ± 0.007 | 0.151 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 13.8 | 12.2 | 149.4 | 74.6 |
| small ResNet + CBAM, mean pool | 14.4 | 11.6 | 149.2 | 74.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.486 ± 0.030 | 0.443 ± 0.059 | 0.582 ± 0.130 | 0.709 ± 0.053 | 0.542 ± 0.040 |
| small ResNet + CBAM, mean pool | 0.517 ± 0.035 | 0.503 ± 0.053 | 0.548 ± 0.041 | 0.714 ± 0.022 | 0.589 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 76.6 | 96.4 | 32.2 | 44.8 |
| small ResNet + CBAM, mean pool | 87.0 | 86.0 | 34.8 | 42.2 |
