# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.686 ± 0.043 | 0.192 ± 0.082 | 0.744 ± 0.057 | 0.077 ± 0.016 | 0.110 ± 0.030 |
| small ResNet + ECA, mean pool | 0.573 ± 0.074 | 0.346 ± 0.105 | 0.599 ± 0.090 | 0.091 ± 0.018 | 0.143 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 5.0 | 21.0 | 57.4 | 166.6 |
| small ResNet + ECA, mean pool | 9.0 | 17.0 | 89.8 | 134.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.467 ± 0.016 | 0.403 ± 0.043 | 0.610 ± 0.063 | 0.700 ± 0.016 | 0.511 ± 0.033 |
| small ResNet + ECA, mean pool | 0.450 ± 0.014 | 0.357 ± 0.039 | 0.660 ± 0.046 | 0.703 ± 0.010 | 0.473 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69.8 | 103.2 | 30.0 | 47.0 |
| small ResNet + ECA, mean pool | 61.8 | 111.2 | 26.2 | 50.8 |
