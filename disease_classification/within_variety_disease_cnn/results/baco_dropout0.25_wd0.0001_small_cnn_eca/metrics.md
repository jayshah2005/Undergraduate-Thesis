# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.525 ± 0.055 | 0.602 ± 0.117 | 0.467 ± 0.144 | 0.465 ± 0.043 | 0.520 ± 0.052 |
| CNN + ECA, mean pool | 0.573 ± 0.014 | 0.591 ± 0.106 | 0.560 ± 0.081 | 0.505 ± 0.013 | 0.541 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 64.4 | 42.6 | 75.2 | 65.8 |
| CNN + ECA, mean pool | 63.2 | 43.8 | 62.0 | 79.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.521 ± 0.021 | 0.437 ± 0.116 | 0.621 ± 0.105 | 0.580 ± 0.015 | 0.491 ± 0.083 |
| CNN + ECA, mean pool | 0.505 ± 0.039 | 0.399 ± 0.090 | 0.632 ± 0.028 | 0.559 ± 0.048 | 0.463 ± 0.078 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 59.0 | 76.0 | 42.8 | 70.2 |
| CNN + ECA, mean pool | 53.8 | 81.2 | 41.6 | 71.4 |
