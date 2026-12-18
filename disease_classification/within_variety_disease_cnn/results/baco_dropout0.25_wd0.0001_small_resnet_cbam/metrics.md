# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.520 ± 0.067 | 0.621 ± 0.128 | 0.444 ± 0.141 | 0.462 ± 0.053 | 0.524 ± 0.068 |
| small ResNet + CBAM, mean pool | 0.548 ± 0.055 | 0.607 ± 0.121 | 0.504 ± 0.152 | 0.486 ± 0.040 | 0.534 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66.4 | 40.6 | 78.4 | 62.6 |
| small ResNet + CBAM, mean pool | 65.0 | 42.0 | 70.0 | 71.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.496 ± 0.011 | 0.464 ± 0.090 | 0.535 ± 0.115 | 0.546 ± 0.019 | 0.496 ± 0.051 |
| small ResNet + CBAM, mean pool | 0.479 ± 0.018 | 0.354 ± 0.043 | 0.628 ± 0.074 | 0.534 ± 0.028 | 0.424 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 62.6 | 72.4 | 52.6 | 60.4 |
| small ResNet + CBAM, mean pool | 47.8 | 87.2 | 42.0 | 71.0 |
