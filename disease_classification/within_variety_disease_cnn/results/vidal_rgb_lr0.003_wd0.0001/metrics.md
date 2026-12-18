# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.494 ± 0.107 | 0.346 ± 0.141 | 0.511 ± 0.134 | 0.074 ± 0.016 | 0.121 ± 0.030 |
| CNN, mean pool | 0.553 ± 0.035 | 0.346 ± 0.077 | 0.577 ± 0.037 | 0.087 ± 0.020 | 0.139 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9.0 | 17.0 | 109.6 | 114.4 |
| CNN, mean pool | 9.0 | 17.0 | 94.8 | 129.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.485 ± 0.028 | 0.440 ± 0.056 | 0.584 ± 0.062 | 0.704 ± 0.020 | 0.540 ± 0.043 |
| CNN, mean pool | 0.475 ± 0.036 | 0.408 ± 0.061 | 0.626 ± 0.046 | 0.709 ± 0.026 | 0.516 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 76.2 | 96.8 | 32.0 | 45.0 |
| CNN, mean pool | 70.6 | 102.4 | 28.8 | 48.2 |
