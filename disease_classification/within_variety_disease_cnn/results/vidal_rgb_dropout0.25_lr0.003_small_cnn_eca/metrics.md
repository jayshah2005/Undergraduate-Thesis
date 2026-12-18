# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.580 ± 0.143 | 0.254 ± 0.155 | 0.618 ± 0.176 | 0.067 ± 0.020 | 0.103 ± 0.039 |
| CNN + ECA, mean pool | 0.474 ± 0.116 | 0.400 ± 0.129 | 0.483 ± 0.144 | 0.081 ± 0.007 | 0.134 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 6.6 | 19.4 | 85.6 | 138.4 |
| CNN + ECA, mean pool | 10.4 | 15.6 | 115.8 | 108.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.486 ± 0.047 | 0.440 ± 0.063 | 0.587 ± 0.066 | 0.704 ± 0.042 | 0.541 ± 0.057 |
| CNN + ECA, mean pool | 0.477 ± 0.013 | 0.416 ± 0.022 | 0.613 ± 0.011 | 0.707 ± 0.007 | 0.524 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 76.2 | 96.8 | 31.8 | 45.2 |
| CNN + ECA, mean pool | 72.0 | 101.0 | 29.8 | 47.2 |
