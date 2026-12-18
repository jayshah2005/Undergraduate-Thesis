# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.380 ± 0.055 | 0.554 ± 0.129 | 0.360 ± 0.073 | 0.090 ± 0.014 | 0.155 ± 0.025 |
| small ResNet + CBAM, mean pool | 0.410 ± 0.052 | 0.515 ± 0.080 | 0.397 ± 0.065 | 0.090 ± 0.007 | 0.153 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 14.4 | 11.6 | 143.4 | 80.6 |
| small ResNet + CBAM, mean pool | 13.4 | 12.6 | 135.0 | 89.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.479 ± 0.031 | 0.443 ± 0.071 | 0.561 ± 0.057 | 0.693 ± 0.007 | 0.538 ± 0.054 |
| small ResNet + CBAM, mean pool | 0.534 ± 0.046 | 0.523 ± 0.080 | 0.561 ± 0.063 | 0.727 ± 0.026 | 0.606 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 76.6 | 96.4 | 33.8 | 43.2 |
| small ResNet + CBAM, mean pool | 90.4 | 82.6 | 33.8 | 43.2 |
