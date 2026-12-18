# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.484 ± 0.108 | 0.438 ± 0.160 | 0.489 ± 0.135 | 0.090 ± 0.020 | 0.148 ± 0.035 |
| CNN + CBAM, mean pool | 0.416 ± 0.075 | 0.554 ± 0.093 | 0.400 ± 0.091 | 0.097 ± 0.010 | 0.165 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11.4 | 14.6 | 114.4 | 109.6 |
| CNN + CBAM, mean pool | 14.4 | 11.6 | 134.4 | 89.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.474 ± 0.035 | 0.486 ± 0.091 | 0.447 ± 0.130 | 0.665 ± 0.027 | 0.557 ± 0.058 |
| CNN + CBAM, mean pool | 0.479 ± 0.040 | 0.439 ± 0.053 | 0.569 ± 0.068 | 0.696 ± 0.040 | 0.537 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 84.0 | 89.0 | 42.6 | 34.4 |
| CNN + CBAM, mean pool | 76.0 | 97.0 | 33.2 | 43.8 |
