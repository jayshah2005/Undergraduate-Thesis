# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.382 ± 0.062 | 0.531 ± 0.103 | 0.365 ± 0.067 | 0.089 ± 0.019 | 0.152 ± 0.032 |
| CNN + CBAM, mean pool | 0.357 ± 0.107 | 0.538 ± 0.174 | 0.336 ± 0.138 | 0.084 ± 0.013 | 0.145 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 13.8 | 12.2 | 142.2 | 81.8 |
| CNN + CBAM, mean pool | 14.0 | 12.0 | 148.8 | 75.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.482 ± 0.029 | 0.460 ± 0.046 | 0.532 ± 0.030 | 0.688 ± 0.020 | 0.551 ± 0.039 |
| CNN + CBAM, mean pool | 0.473 ± 0.014 | 0.446 ± 0.056 | 0.532 ± 0.101 | 0.685 ± 0.027 | 0.538 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 79.6 | 93.4 | 36.0 | 41.0 |
| CNN + CBAM, mean pool | 77.2 | 95.8 | 36.0 | 41.0 |
