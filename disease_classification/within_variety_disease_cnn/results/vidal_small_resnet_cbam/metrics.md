# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.307 ± 0.065 | 0.608 ± 0.088 | 0.272 ± 0.082 | 0.088 ± 0.004 | 0.154 ± 0.008 |
| small ResNet + CBAM, mean pool | 0.409 ± 0.039 | 0.523 ± 0.064 | 0.396 ± 0.038 | 0.092 ± 0.015 | 0.156 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 15.8 | 10.2 | 163.0 | 61.0 |
| small ResNet + CBAM, mean pool | 13.6 | 12.4 | 135.4 | 88.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.477 ± 0.023 | 0.445 ± 0.043 | 0.548 ± 0.034 | 0.688 ± 0.015 | 0.540 ± 0.035 |
| small ResNet + CBAM, mean pool | 0.495 ± 0.025 | 0.462 ± 0.057 | 0.569 ± 0.083 | 0.708 ± 0.025 | 0.558 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 77.0 | 96.0 | 34.8 | 42.2 |
| small ResNet + CBAM, mean pool | 80.0 | 93.0 | 33.2 | 43.8 |
