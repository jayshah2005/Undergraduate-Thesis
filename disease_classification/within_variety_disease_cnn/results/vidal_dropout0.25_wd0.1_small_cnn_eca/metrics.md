# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.421 ± 0.042 | 0.454 ± 0.092 | 0.417 ± 0.057 | 0.082 ± 0.009 | 0.139 ± 0.016 |
| CNN + ECA, mean pool | 0.404 ± 0.067 | 0.454 ± 0.123 | 0.398 ± 0.088 | 0.079 ± 0.010 | 0.135 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 11.8 | 14.2 | 130.6 | 93.4 |
| CNN + ECA, mean pool | 11.8 | 14.2 | 134.8 | 89.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.487 ± 0.023 | 0.461 ± 0.049 | 0.545 ± 0.040 | 0.695 ± 0.008 | 0.553 ± 0.036 |
| CNN + ECA, mean pool | 0.489 ± 0.026 | 0.466 ± 0.046 | 0.540 ± 0.072 | 0.695 ± 0.026 | 0.557 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 79.8 | 93.2 | 35.0 | 42.0 |
| CNN + ECA, mean pool | 80.6 | 92.4 | 35.4 | 41.6 |
