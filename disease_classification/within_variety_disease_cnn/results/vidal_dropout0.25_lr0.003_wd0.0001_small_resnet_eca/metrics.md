# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.364 ± 0.058 | 0.562 ± 0.089 | 0.341 ± 0.071 | 0.090 ± 0.009 | 0.155 ± 0.016 |
| small ResNet + ECA, mean pool | 0.464 ± 0.130 | 0.377 ± 0.223 | 0.474 ± 0.168 | 0.072 ± 0.022 | 0.120 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 14.6 | 11.4 | 147.6 | 76.4 |
| small ResNet + ECA, mean pool | 9.8 | 16.2 | 117.8 | 106.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.474 ± 0.035 | 0.368 ± 0.076 | 0.712 ± 0.079 | 0.743 ± 0.029 | 0.488 ± 0.067 |
| small ResNet + ECA, mean pool | 0.515 ± 0.037 | 0.474 ± 0.078 | 0.608 ± 0.080 | 0.732 ± 0.024 | 0.572 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 63.6 | 109.4 | 22.2 | 54.8 |
| small ResNet + ECA, mean pool | 82.0 | 91.0 | 30.2 | 46.8 |
