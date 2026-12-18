# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.367 ± 0.042 | 0.485 ± 0.111 | 0.354 ± 0.057 | 0.079 ± 0.012 | 0.136 ± 0.021 |
| small ResNet + ECA, mean pool | 0.425 ± 0.114 | 0.500 ± 0.139 | 0.416 ± 0.142 | 0.090 ± 0.008 | 0.152 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 12.6 | 13.4 | 144.8 | 79.2 |
| small ResNet + ECA, mean pool | 13.0 | 13.0 | 130.8 | 93.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.486 ± 0.055 | 0.421 ± 0.132 | 0.631 ± 0.123 | 0.721 ± 0.018 | 0.521 ± 0.105 |
| small ResNet + ECA, mean pool | 0.499 ± 0.051 | 0.476 ± 0.106 | 0.551 ± 0.078 | 0.702 ± 0.019 | 0.563 ± 0.084 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 72.8 | 100.2 | 28.4 | 48.6 |
| small ResNet + ECA, mean pool | 82.4 | 90.6 | 34.6 | 42.4 |
