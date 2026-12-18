# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.422 ± 0.091 | 0.431 ± 0.107 | 0.421 ± 0.110 | 0.080 ± 0.014 | 0.134 ± 0.023 |
| CNN + ECA, mean pool | 0.511 ± 0.108 | 0.346 ± 0.133 | 0.530 ± 0.134 | 0.077 ± 0.015 | 0.125 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 11.2 | 14.8 | 129.6 | 94.4 |
| CNN + ECA, mean pool | 9.0 | 17.0 | 105.2 | 118.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.466 ± 0.010 | 0.401 ± 0.019 | 0.610 ± 0.033 | 0.698 ± 0.013 | 0.509 ± 0.015 |
| CNN + ECA, mean pool | 0.457 ± 0.017 | 0.361 ± 0.030 | 0.673 ± 0.036 | 0.712 ± 0.018 | 0.478 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 69.4 | 103.6 | 30.0 | 47.0 |
| CNN + ECA, mean pool | 62.4 | 110.6 | 25.2 | 51.8 |
