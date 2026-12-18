# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.383 ± 0.107 | 0.523 ± 0.111 | 0.367 ± 0.131 | 0.088 ± 0.008 | 0.149 ± 0.014 |
| small ResNet + ECA, mean pool | 0.440 ± 0.082 | 0.431 ± 0.169 | 0.441 ± 0.107 | 0.080 ± 0.022 | 0.134 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 13.6 | 12.4 | 141.8 | 82.2 |
| small ResNet + ECA, mean pool | 11.2 | 14.8 | 125.2 | 98.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.483 ± 0.062 | 0.422 ± 0.141 | 0.621 ± 0.159 | 0.719 ± 0.058 | 0.519 ± 0.114 |
| small ResNet + ECA, mean pool | 0.518 ± 0.029 | 0.497 ± 0.064 | 0.564 ± 0.108 | 0.722 ± 0.037 | 0.586 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 73.0 | 100.0 | 29.2 | 47.8 |
| small ResNet + ECA, mean pool | 86.0 | 87.0 | 33.6 | 43.4 |
