# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.485 ± 0.104 | 0.438 ± 0.117 | 0.490 ± 0.125 | 0.091 ± 0.019 | 0.150 ± 0.031 |
| CNN + ECA, mean pool | 0.442 ± 0.031 | 0.415 ± 0.117 | 0.446 ± 0.040 | 0.079 ± 0.019 | 0.133 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 11.4 | 14.6 | 114.2 | 109.8 |
| CNN + ECA, mean pool | 10.8 | 15.2 | 124.2 | 99.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.490 ± 0.012 | 0.461 ± 0.040 | 0.553 ± 0.083 | 0.700 ± 0.023 | 0.555 ± 0.023 |
| CNN + ECA, mean pool | 0.498 ± 0.042 | 0.450 ± 0.048 | 0.608 ± 0.085 | 0.721 ± 0.046 | 0.553 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 79.8 | 93.2 | 34.4 | 42.6 |
| CNN + ECA, mean pool | 77.8 | 95.2 | 30.2 | 46.8 |
