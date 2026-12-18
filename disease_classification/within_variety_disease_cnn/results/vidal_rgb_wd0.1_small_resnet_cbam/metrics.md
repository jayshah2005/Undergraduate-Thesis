# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.546 ± 0.158 | 0.392 ± 0.191 | 0.564 ± 0.198 | 0.094 ± 0.011 | 0.148 ± 0.024 |
| small ResNet + CBAM, mean pool | 0.624 ± 0.107 | 0.292 ± 0.126 | 0.662 ± 0.131 | 0.091 ± 0.022 | 0.137 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10.2 | 15.8 | 97.6 | 126.4 |
| small ResNet + CBAM, mean pool | 7.6 | 18.4 | 75.6 | 148.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.470 ± 0.012 | 0.395 ± 0.044 | 0.639 ± 0.073 | 0.713 ± 0.020 | 0.507 ± 0.031 |
| small ResNet + CBAM, mean pool | 0.481 ± 0.010 | 0.436 ± 0.039 | 0.582 ± 0.090 | 0.703 ± 0.031 | 0.537 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 68.4 | 104.6 | 27.8 | 49.2 |
| small ResNet + CBAM, mean pool | 75.4 | 97.6 | 32.2 | 44.8 |
