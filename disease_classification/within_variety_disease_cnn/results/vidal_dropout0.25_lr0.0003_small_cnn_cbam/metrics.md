# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.580 ± 0.099 | 0.423 ± 0.161 | 0.598 ± 0.125 | 0.108 ± 0.025 | 0.170 ± 0.042 |
| CNN + CBAM, mean pool | 0.458 ± 0.117 | 0.492 ± 0.142 | 0.454 ± 0.141 | 0.096 ± 0.021 | 0.160 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11.0 | 15.0 | 90.0 | 134.0 |
| CNN + CBAM, mean pool | 12.8 | 13.2 | 122.2 | 101.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.474 ± 0.049 | 0.442 ± 0.080 | 0.548 ± 0.064 | 0.685 ± 0.032 | 0.535 ± 0.067 |
| CNN + CBAM, mean pool | 0.485 ± 0.045 | 0.436 ± 0.094 | 0.595 ± 0.095 | 0.707 ± 0.030 | 0.535 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 76.4 | 96.6 | 34.8 | 42.2 |
| CNN + CBAM, mean pool | 75.4 | 97.6 | 31.2 | 45.8 |
