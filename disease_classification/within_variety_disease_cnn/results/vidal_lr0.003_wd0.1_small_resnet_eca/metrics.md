# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.426 ± 0.121 | 0.438 ± 0.148 | 0.425 ± 0.150 | 0.080 ± 0.014 | 0.135 ± 0.025 |
| small ResNet + ECA, mean pool | 0.436 ± 0.135 | 0.454 ± 0.179 | 0.434 ± 0.171 | 0.083 ± 0.011 | 0.139 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 11.4 | 14.6 | 128.8 | 95.2 |
| small ResNet + ECA, mean pool | 11.8 | 14.2 | 126.8 | 97.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.462 ± 0.062 | 0.372 ± 0.166 | 0.665 ± 0.200 | 0.732 ± 0.069 | 0.471 ± 0.143 |
| small ResNet + ECA, mean pool | 0.520 ± 0.055 | 0.491 ± 0.111 | 0.584 ± 0.105 | 0.725 ± 0.035 | 0.580 ± 0.088 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 64.4 | 108.6 | 25.8 | 51.2 |
| small ResNet + ECA, mean pool | 85.0 | 88.0 | 32.0 | 45.0 |
