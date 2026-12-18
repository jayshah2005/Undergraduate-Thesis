# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.466 ± 0.159 | 0.492 ± 0.245 | 0.463 ± 0.203 | 0.094 ± 0.024 | 0.156 ± 0.042 |
| small ResNet + ECA, mean pool | 0.489 ± 0.132 | 0.423 ± 0.094 | 0.496 ± 0.156 | 0.092 ± 0.020 | 0.149 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 12.8 | 13.2 | 120.4 | 103.6 |
| small ResNet + ECA, mean pool | 11.0 | 15.0 | 112.8 | 111.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.459 ± 0.019 | 0.407 ± 0.037 | 0.577 ± 0.055 | 0.684 ± 0.022 | 0.509 ± 0.030 |
| small ResNet + ECA, mean pool | 0.467 ± 0.014 | 0.424 ± 0.027 | 0.564 ± 0.031 | 0.686 ± 0.012 | 0.524 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 70.4 | 102.6 | 32.6 | 44.4 |
| small ResNet + ECA, mean pool | 73.4 | 99.6 | 33.6 | 43.4 |
