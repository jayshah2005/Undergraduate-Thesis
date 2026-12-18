# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.480 ± 0.117 | 0.400 ± 0.114 | 0.489 ± 0.142 | 0.084 ± 0.014 | 0.138 ± 0.021 |
| small ResNet + CBAM, mean pool | 0.350 ± 0.094 | 0.608 ± 0.117 | 0.321 ± 0.118 | 0.094 ± 0.004 | 0.162 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10.4 | 15.6 | 114.4 | 109.6 |
| small ResNet + CBAM, mean pool | 15.8 | 10.2 | 152.2 | 71.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.474 ± 0.034 | 0.435 ± 0.069 | 0.561 ± 0.072 | 0.689 ± 0.024 | 0.531 ± 0.057 |
| small ResNet + CBAM, mean pool | 0.482 ± 0.029 | 0.420 ± 0.062 | 0.623 ± 0.057 | 0.714 ± 0.018 | 0.527 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 75.2 | 97.8 | 33.8 | 43.2 |
| small ResNet + CBAM, mean pool | 72.6 | 100.4 | 29.0 | 48.0 |
