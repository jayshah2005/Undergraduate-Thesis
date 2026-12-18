# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.414 ± 0.138 | 0.454 ± 0.126 | 0.410 ± 0.167 | 0.083 ± 0.009 | 0.139 ± 0.011 |
| CNN, mean pool | 0.455 ± 0.071 | 0.454 ± 0.083 | 0.455 ± 0.089 | 0.088 ± 0.003 | 0.147 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 11.8 | 14.2 | 132.2 | 91.8 |
| CNN, mean pool | 11.8 | 14.2 | 122.0 | 102.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.467 ± 0.029 | 0.410 ± 0.078 | 0.595 ± 0.115 | 0.697 ± 0.031 | 0.513 ± 0.060 |
| CNN, mean pool | 0.504 ± 0.023 | 0.488 ± 0.046 | 0.540 ± 0.076 | 0.706 ± 0.027 | 0.576 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 71.0 | 102.0 | 31.2 | 45.8 |
| CNN, mean pool | 84.4 | 88.6 | 35.4 | 41.6 |
