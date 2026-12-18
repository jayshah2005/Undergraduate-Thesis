# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.477 ± 0.079 | 0.385 ± 0.072 | 0.487 ± 0.094 | 0.081 ± 0.012 | 0.133 ± 0.019 |
| small ResNet + ECA, mean pool | 0.483 ± 0.155 | 0.392 ± 0.171 | 0.494 ± 0.190 | 0.081 ± 0.020 | 0.131 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 10.0 | 16.0 | 114.8 | 109.2 |
| small ResNet + ECA, mean pool | 10.2 | 15.8 | 113.4 | 110.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.470 ± 0.016 | 0.414 ± 0.032 | 0.595 ± 0.034 | 0.696 ± 0.013 | 0.519 ± 0.026 |
| small ResNet + ECA, mean pool | 0.471 ± 0.010 | 0.397 ± 0.032 | 0.639 ± 0.058 | 0.713 ± 0.022 | 0.509 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 71.6 | 101.4 | 31.2 | 45.8 |
| small ResNet + ECA, mean pool | 68.6 | 104.4 | 27.8 | 49.2 |
