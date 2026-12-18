# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.515 ± 0.160 | 0.362 ± 0.173 | 0.533 ± 0.197 | 0.082 ± 0.017 | 0.130 ± 0.029 |
| CNN, mean pool | 0.532 ± 0.214 | 0.292 ± 0.205 | 0.560 ± 0.261 | 0.056 ± 0.034 | 0.093 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9.4 | 16.6 | 104.6 | 119.4 |
| CNN, mean pool | 7.6 | 18.4 | 98.6 | 125.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.472 ± 0.019 | 0.397 ± 0.047 | 0.642 ± 0.069 | 0.714 ± 0.024 | 0.508 ± 0.037 |
| CNN, mean pool | 0.455 ± 0.013 | 0.392 ± 0.051 | 0.597 ± 0.076 | 0.688 ± 0.014 | 0.497 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 68.6 | 104.4 | 27.6 | 49.4 |
| CNN, mean pool | 67.8 | 105.2 | 31.0 | 46.0 |
