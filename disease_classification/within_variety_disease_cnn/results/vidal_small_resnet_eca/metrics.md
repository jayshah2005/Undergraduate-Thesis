# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.514 ± 0.152 | 0.415 ± 0.208 | 0.526 ± 0.191 | 0.090 ± 0.020 | 0.144 ± 0.039 |
| small ResNet + ECA, mean pool | 0.422 ± 0.074 | 0.508 ± 0.113 | 0.412 ± 0.093 | 0.091 ± 0.011 | 0.154 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 10.8 | 15.2 | 106.2 | 117.8 |
| small ResNet + ECA, mean pool | 13.2 | 12.8 | 131.6 | 92.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.469 ± 0.028 | 0.430 ± 0.072 | 0.556 ± 0.087 | 0.686 ± 0.021 | 0.526 ± 0.054 |
| small ResNet + ECA, mean pool | 0.525 ± 0.032 | 0.484 ± 0.094 | 0.616 ± 0.146 | 0.747 ± 0.051 | 0.581 ± 0.063 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 74.4 | 98.6 | 34.2 | 42.8 |
| small ResNet + ECA, mean pool | 83.8 | 89.2 | 29.6 | 47.4 |
