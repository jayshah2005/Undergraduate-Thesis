# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.461 ± 0.131 | 0.423 ± 0.146 | 0.465 ± 0.161 | 0.084 ± 0.016 | 0.139 ± 0.026 |
| small ResNet + CBAM, mean pool | 0.330 ± 0.037 | 0.669 ± 0.044 | 0.291 ± 0.040 | 0.099 ± 0.008 | 0.172 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 11.0 | 15.0 | 119.8 | 104.2 |
| small ResNet + CBAM, mean pool | 17.4 | 8.6 | 158.8 | 65.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.488 ± 0.025 | 0.477 ± 0.045 | 0.512 ± 0.055 | 0.687 ± 0.020 | 0.563 ± 0.033 |
| small ResNet + CBAM, mean pool | 0.478 ± 0.037 | 0.405 ± 0.077 | 0.642 ± 0.071 | 0.717 ± 0.022 | 0.514 ± 0.068 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 82.6 | 90.4 | 37.6 | 39.4 |
| small ResNet + CBAM, mean pool | 70.0 | 103.0 | 27.6 | 49.4 |
