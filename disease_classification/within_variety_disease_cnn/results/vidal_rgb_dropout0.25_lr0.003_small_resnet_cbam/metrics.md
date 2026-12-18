# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.527 ± 0.151 | 0.392 ± 0.223 | 0.543 ± 0.192 | 0.085 ± 0.025 | 0.137 ± 0.050 |
| small ResNet + CBAM, mean pool | 0.482 ± 0.175 | 0.446 ± 0.215 | 0.487 ± 0.220 | 0.090 ± 0.012 | 0.147 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10.2 | 15.8 | 102.4 | 121.6 |
| small ResNet + CBAM, mean pool | 11.6 | 14.4 | 115.0 | 109.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.483 ± 0.012 | 0.421 ± 0.043 | 0.623 ± 0.067 | 0.717 ± 0.018 | 0.529 ± 0.030 |
| small ResNet + CBAM, mean pool | 0.475 ± 0.007 | 0.415 ± 0.024 | 0.610 ± 0.036 | 0.706 ± 0.008 | 0.522 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 72.8 | 100.2 | 29.0 | 48.0 |
| small ResNet + CBAM, mean pool | 71.8 | 101.2 | 30.0 | 47.0 |
