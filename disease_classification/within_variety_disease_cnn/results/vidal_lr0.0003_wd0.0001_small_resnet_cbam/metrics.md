# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.416 ± 0.050 | 0.469 ± 0.120 | 0.410 ± 0.069 | 0.083 ± 0.011 | 0.141 ± 0.021 |
| small ResNet + CBAM, mean pool | 0.368 ± 0.052 | 0.554 ± 0.080 | 0.346 ± 0.064 | 0.090 ± 0.009 | 0.154 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 12.2 | 13.8 | 132.2 | 91.8 |
| small ResNet + CBAM, mean pool | 14.4 | 11.6 | 146.4 | 77.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.488 ± 0.016 | 0.451 ± 0.031 | 0.571 ± 0.058 | 0.703 ± 0.022 | 0.549 ± 0.023 |
| small ResNet + CBAM, mean pool | 0.525 ± 0.067 | 0.523 ± 0.110 | 0.530 ± 0.034 | 0.710 ± 0.034 | 0.598 ± 0.087 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 78.0 | 95.0 | 33.0 | 44.0 |
| small ResNet + CBAM, mean pool | 90.4 | 82.6 | 36.2 | 40.8 |
