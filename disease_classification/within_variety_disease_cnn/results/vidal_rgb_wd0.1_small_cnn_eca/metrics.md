# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.663 ± 0.112 | 0.254 ± 0.100 | 0.711 ± 0.134 | 0.103 ± 0.044 | 0.138 ± 0.034 |
| CNN + ECA, mean pool | 0.517 ± 0.099 | 0.431 ± 0.145 | 0.527 ± 0.122 | 0.095 ± 0.021 | 0.154 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 6.6 | 19.4 | 64.8 | 159.2 |
| CNN + ECA, mean pool | 11.2 | 14.8 | 106.0 | 118.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.471 ± 0.017 | 0.383 ± 0.045 | 0.670 ± 0.105 | 0.727 ± 0.044 | 0.499 ± 0.031 |
| CNN + ECA, mean pool | 0.462 ± 0.015 | 0.383 ± 0.039 | 0.639 ± 0.055 | 0.705 ± 0.017 | 0.495 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 66.2 | 106.8 | 25.4 | 51.6 |
| CNN + ECA, mean pool | 66.2 | 106.8 | 27.8 | 49.2 |
