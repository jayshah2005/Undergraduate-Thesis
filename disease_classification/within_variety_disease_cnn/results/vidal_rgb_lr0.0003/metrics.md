# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.566 ± 0.065 | 0.354 ± 0.142 | 0.591 ± 0.086 | 0.088 ± 0.021 | 0.141 ± 0.039 |
| CNN, mean pool | 0.608 ± 0.044 | 0.238 ± 0.088 | 0.651 ± 0.054 | 0.073 ± 0.020 | 0.111 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9.2 | 16.8 | 91.6 | 132.4 |
| CNN, mean pool | 6.2 | 19.8 | 78.2 | 145.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.444 ± 0.035 | 0.323 ± 0.083 | 0.717 ± 0.104 | 0.723 ± 0.035 | 0.440 ± 0.085 |
| CNN, mean pool | 0.454 ± 0.016 | 0.366 ± 0.050 | 0.652 ± 0.067 | 0.704 ± 0.015 | 0.480 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55.8 | 117.2 | 21.8 | 55.2 |
| CNN, mean pool | 63.4 | 109.6 | 26.8 | 50.2 |
