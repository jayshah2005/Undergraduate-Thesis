# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.374 ± 0.048 | 0.546 ± 0.088 | 0.354 ± 0.062 | 0.089 ± 0.007 | 0.153 ± 0.013 |
| small ResNet + CBAM, mean pool | 0.423 ± 0.058 | 0.477 ± 0.100 | 0.417 ± 0.072 | 0.087 ± 0.012 | 0.146 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 14.2 | 11.8 | 144.8 | 79.2 |
| small ResNet + CBAM, mean pool | 12.4 | 13.6 | 130.6 | 93.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.474 ± 0.022 | 0.418 ± 0.064 | 0.600 ± 0.083 | 0.703 ± 0.018 | 0.522 ± 0.049 |
| small ResNet + CBAM, mean pool | 0.493 ± 0.013 | 0.458 ± 0.031 | 0.571 ± 0.066 | 0.707 ± 0.022 | 0.555 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 72.4 | 100.6 | 30.8 | 46.2 |
| small ResNet + CBAM, mean pool | 79.2 | 93.8 | 33.0 | 44.0 |
