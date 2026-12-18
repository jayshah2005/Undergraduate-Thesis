# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.409 ± 0.119 | 0.485 ± 0.167 | 0.400 ± 0.152 | 0.084 ± 0.010 | 0.142 ± 0.022 |
| small ResNet + CBAM, mean pool | 0.408 ± 0.091 | 0.477 ± 0.150 | 0.400 ± 0.117 | 0.084 ± 0.012 | 0.142 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 12.6 | 13.4 | 134.4 | 89.6 |
| small ResNet + CBAM, mean pool | 12.4 | 13.6 | 134.4 | 89.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.509 ± 0.042 | 0.494 ± 0.065 | 0.543 ± 0.051 | 0.707 ± 0.031 | 0.580 ± 0.051 |
| small ResNet + CBAM, mean pool | 0.474 ± 0.017 | 0.403 ± 0.052 | 0.631 ± 0.101 | 0.715 ± 0.036 | 0.513 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 85.4 | 87.6 | 35.2 | 41.8 |
| small ResNet + CBAM, mean pool | 69.8 | 103.2 | 28.4 | 48.6 |
