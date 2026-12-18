# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.526 ± 0.102 | 0.438 ± 0.190 | 0.536 ± 0.132 | 0.094 ± 0.027 | 0.154 ± 0.051 |
| CNN + CBAM, mean pool | 0.470 ± 0.133 | 0.508 ± 0.113 | 0.466 ± 0.155 | 0.104 ± 0.030 | 0.171 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11.4 | 14.6 | 104.0 | 120.0 |
| CNN + CBAM, mean pool | 13.2 | 12.8 | 119.6 | 104.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.483 ± 0.040 | 0.460 ± 0.064 | 0.535 ± 0.047 | 0.689 ± 0.027 | 0.550 ± 0.052 |
| CNN + CBAM, mean pool | 0.510 ± 0.069 | 0.472 ± 0.122 | 0.595 ± 0.089 | 0.720 ± 0.040 | 0.564 ± 0.098 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 79.6 | 93.4 | 35.8 | 41.2 |
| CNN + CBAM, mean pool | 81.6 | 91.4 | 31.2 | 45.8 |
