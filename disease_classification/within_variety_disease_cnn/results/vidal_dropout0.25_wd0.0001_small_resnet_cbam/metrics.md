# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.386 ± 0.056 | 0.438 ± 0.173 | 0.380 ± 0.078 | 0.074 ± 0.023 | 0.126 ± 0.040 |
| small ResNet + CBAM, mean pool | 0.325 ± 0.088 | 0.546 ± 0.181 | 0.299 ± 0.119 | 0.081 ± 0.017 | 0.140 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 11.4 | 14.6 | 138.8 | 85.2 |
| small ResNet + CBAM, mean pool | 14.2 | 11.8 | 157.0 | 67.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.487 ± 0.034 | 0.449 ± 0.056 | 0.574 ± 0.040 | 0.702 ± 0.022 | 0.546 ± 0.046 |
| small ResNet + CBAM, mean pool | 0.477 ± 0.036 | 0.412 ± 0.101 | 0.623 ± 0.118 | 0.713 ± 0.017 | 0.515 ± 0.081 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 77.6 | 95.4 | 32.8 | 44.2 |
| small ResNet + CBAM, mean pool | 71.2 | 101.8 | 29.0 | 48.0 |
