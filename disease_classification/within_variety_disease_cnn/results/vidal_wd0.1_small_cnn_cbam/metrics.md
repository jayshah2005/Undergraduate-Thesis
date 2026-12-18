# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.534 ± 0.085 | 0.423 ± 0.112 | 0.547 ± 0.106 | 0.098 ± 0.011 | 0.157 ± 0.021 |
| CNN + CBAM, mean pool | 0.444 ± 0.089 | 0.454 ± 0.142 | 0.443 ± 0.114 | 0.085 ± 0.014 | 0.143 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11.0 | 15.0 | 101.4 | 122.6 |
| CNN + CBAM, mean pool | 11.8 | 14.2 | 124.8 | 99.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.500 ± 0.067 | 0.487 ± 0.143 | 0.530 ± 0.114 | 0.697 ± 0.022 | 0.565 ± 0.098 |
| CNN + CBAM, mean pool | 0.483 ± 0.036 | 0.458 ± 0.098 | 0.540 ± 0.121 | 0.693 ± 0.019 | 0.546 ± 0.070 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 84.2 | 88.8 | 36.2 | 40.8 |
| CNN + CBAM, mean pool | 79.2 | 93.8 | 35.4 | 41.6 |
