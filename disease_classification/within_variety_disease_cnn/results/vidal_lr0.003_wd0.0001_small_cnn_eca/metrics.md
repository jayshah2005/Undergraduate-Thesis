# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.450 ± 0.109 | 0.400 ± 0.120 | 0.456 ± 0.135 | 0.078 ± 0.009 | 0.130 ± 0.017 |
| CNN + ECA, mean pool | 0.406 ± 0.046 | 0.508 ± 0.050 | 0.395 ± 0.054 | 0.089 ± 0.009 | 0.151 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 10.4 | 15.6 | 121.8 | 102.2 |
| CNN + ECA, mean pool | 13.2 | 12.8 | 135.6 | 88.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.510 ± 0.053 | 0.490 ± 0.097 | 0.556 ± 0.072 | 0.711 ± 0.030 | 0.577 ± 0.073 |
| CNN + ECA, mean pool | 0.509 ± 0.018 | 0.502 ± 0.048 | 0.525 ± 0.073 | 0.704 ± 0.019 | 0.585 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 84.8 | 88.2 | 34.2 | 42.8 |
| CNN + ECA, mean pool | 86.8 | 86.2 | 36.6 | 40.4 |
