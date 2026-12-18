# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.581 ± 0.158 | 0.300 ± 0.228 | 0.613 ± 0.197 | 0.066 ± 0.048 | 0.108 ± 0.079 |
| small ResNet + CBAM, mean pool | 0.556 ± 0.091 | 0.377 ± 0.160 | 0.577 ± 0.119 | 0.089 ± 0.020 | 0.143 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 7.8 | 18.2 | 86.6 | 137.4 |
| small ResNet + CBAM, mean pool | 9.8 | 16.2 | 94.8 | 129.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.467 ± 0.021 | 0.400 ± 0.045 | 0.618 ± 0.053 | 0.702 ± 0.019 | 0.508 ± 0.037 |
| small ResNet + CBAM, mean pool | 0.469 ± 0.007 | 0.399 ± 0.049 | 0.626 ± 0.103 | 0.710 ± 0.032 | 0.508 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 69.2 | 103.8 | 29.4 | 47.6 |
| small ResNet + CBAM, mean pool | 69.0 | 104.0 | 28.8 | 48.2 |
