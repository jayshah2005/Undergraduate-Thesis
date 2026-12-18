# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.478 ± 0.147 | 0.408 ± 0.160 | 0.486 ± 0.179 | 0.086 ± 0.019 | 0.140 ± 0.028 |
| CNN, mean pool | 0.426 ± 0.095 | 0.431 ± 0.110 | 0.425 ± 0.117 | 0.080 ± 0.011 | 0.134 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10.6 | 15.4 | 115.2 | 108.8 |
| CNN, mean pool | 11.2 | 14.8 | 128.8 | 95.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.464 ± 0.026 | 0.406 ± 0.055 | 0.595 ± 0.095 | 0.695 ± 0.037 | 0.510 ± 0.043 |
| CNN, mean pool | 0.486 ± 0.048 | 0.420 ± 0.069 | 0.634 ± 0.080 | 0.720 ± 0.049 | 0.528 ± 0.063 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 70.2 | 102.8 | 31.2 | 45.8 |
| CNN, mean pool | 72.6 | 100.4 | 28.2 | 48.8 |
