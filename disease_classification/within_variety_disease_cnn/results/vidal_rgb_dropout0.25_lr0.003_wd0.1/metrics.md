# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.438 ± 0.052 | 0.423 ± 0.077 | 0.439 ± 0.065 | 0.080 ± 0.009 | 0.135 ± 0.016 |
| CNN, mean pool | 0.459 ± 0.102 | 0.423 ± 0.130 | 0.463 ± 0.126 | 0.083 ± 0.014 | 0.138 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 11.0 | 15.0 | 125.6 | 98.4 |
| CNN, mean pool | 11.0 | 15.0 | 120.2 | 103.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.507 ± 0.041 | 0.473 ± 0.056 | 0.584 ± 0.009 | 0.717 ± 0.027 | 0.569 ± 0.049 |
| CNN, mean pool | 0.466 ± 0.017 | 0.393 ± 0.023 | 0.629 ± 0.035 | 0.704 ± 0.021 | 0.504 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 81.8 | 91.2 | 32.0 | 45.0 |
| CNN, mean pool | 68.0 | 105.0 | 28.6 | 48.4 |
