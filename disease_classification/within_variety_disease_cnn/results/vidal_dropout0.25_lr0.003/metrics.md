# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.453 ± 0.063 | 0.454 ± 0.074 | 0.453 ± 0.075 | 0.088 ± 0.011 | 0.147 ± 0.018 |
| CNN, mean pool | 0.455 ± 0.066 | 0.469 ± 0.120 | 0.454 ± 0.082 | 0.090 ± 0.016 | 0.151 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 11.8 | 14.2 | 122.6 | 101.4 |
| CNN, mean pool | 12.2 | 13.8 | 122.4 | 101.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.531 ± 0.033 | 0.506 ± 0.073 | 0.587 ± 0.100 | 0.736 ± 0.032 | 0.597 ± 0.049 |
| CNN, mean pool | 0.487 ± 0.034 | 0.471 ± 0.077 | 0.525 ± 0.096 | 0.690 ± 0.026 | 0.557 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 87.6 | 85.4 | 31.8 | 45.2 |
| CNN, mean pool | 81.4 | 91.6 | 36.6 | 40.4 |
