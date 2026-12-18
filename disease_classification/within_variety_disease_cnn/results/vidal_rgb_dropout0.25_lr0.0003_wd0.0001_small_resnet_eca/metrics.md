# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.610 ± 0.034 | 0.254 ± 0.064 | 0.652 ± 0.035 | 0.079 ± 0.021 | 0.120 ± 0.032 |
| small ResNet + ECA, mean pool | 0.530 ± 0.092 | 0.400 ± 0.150 | 0.546 ± 0.116 | 0.091 ± 0.020 | 0.147 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 6.6 | 19.4 | 78.0 | 146.0 |
| small ResNet + ECA, mean pool | 10.4 | 15.6 | 101.8 | 122.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.456 ± 0.019 | 0.406 ± 0.051 | 0.569 ± 0.076 | 0.680 ± 0.021 | 0.506 ± 0.039 |
| small ResNet + ECA, mean pool | 0.451 ± 0.016 | 0.347 ± 0.054 | 0.686 ± 0.094 | 0.717 ± 0.033 | 0.464 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 70.2 | 102.8 | 33.2 | 43.8 |
| small ResNet + ECA, mean pool | 60.0 | 113.0 | 24.2 | 52.8 |
