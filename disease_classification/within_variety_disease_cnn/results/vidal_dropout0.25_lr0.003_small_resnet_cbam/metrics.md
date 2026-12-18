# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.442 ± 0.157 | 0.477 ± 0.123 | 0.438 ± 0.188 | 0.092 ± 0.012 | 0.152 ± 0.015 |
| small ResNet + CBAM, mean pool | 0.395 ± 0.110 | 0.477 ± 0.150 | 0.386 ± 0.140 | 0.081 ± 0.009 | 0.138 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 12.4 | 13.6 | 126.0 | 98.0 |
| small ResNet + CBAM, mean pool | 12.4 | 13.6 | 137.6 | 86.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.502 ± 0.039 | 0.482 ± 0.076 | 0.548 ± 0.057 | 0.705 ± 0.019 | 0.570 ± 0.057 |
| small ResNet + CBAM, mean pool | 0.525 ± 0.045 | 0.499 ± 0.102 | 0.582 ± 0.116 | 0.732 ± 0.033 | 0.587 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 83.4 | 89.6 | 34.8 | 42.2 |
| small ResNet + CBAM, mean pool | 86.4 | 86.6 | 32.2 | 44.8 |
