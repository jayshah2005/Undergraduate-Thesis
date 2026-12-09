# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.508 [0.468, 0.544] | 0.231 [0.192, 0.308] | 0.540 [0.496, 0.585] | 0.055 [0.043, 0.074] | 0.089 [0.071, 0.119] |
| CNN, mean pool | 0.408 [0.368, 0.448] | 0.385 [0.269, 0.538] | 0.411 [0.371, 0.451] | 0.070 [0.049, 0.094] | 0.119 [0.083, 0.160] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 6 | 20 | 103 | 121 |
| CNN, mean pool | 10 | 16 | 132 | 92 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.524 [0.476, 0.568] | 0.561 [0.503, 0.618] | 0.442 [0.364, 0.519] | 0.693 [0.653, 0.729] | 0.620 [0.573, 0.662] |
| CNN, mean pool | 0.500 [0.452, 0.548] | 0.480 [0.422, 0.538] | 0.545 [0.455, 0.623] | 0.703 [0.655, 0.750] | 0.570 [0.517, 0.620] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 97 | 76 | 43 | 34 |
| CNN, mean pool | 83 | 90 | 35 | 42 |
