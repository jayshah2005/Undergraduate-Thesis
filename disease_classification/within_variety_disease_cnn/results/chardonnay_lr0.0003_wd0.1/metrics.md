# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.540 [0.508, 0.572] | 0.541 [0.508, 0.574] | 0.539 [0.484, 0.594] | 0.528 [0.496, 0.564] | 0.534 [0.504, 0.565] |
| CNN, mean pool | 0.576 [0.548, 0.604] | 0.566 [0.525, 0.607] | 0.586 [0.539, 0.633] | 0.566 [0.535, 0.597] | 0.566 [0.533, 0.596] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 66 | 56 | 59 | 69 |
| CNN, mean pool | 69 | 53 | 53 | 75 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.612 [0.564, 0.656] | 0.420 [0.330, 0.500] | 0.716 [0.660, 0.772] | 0.446 [0.371, 0.513] | 0.433 [0.351, 0.503] |
| CNN, mean pool | 0.636 [0.592, 0.680] | 0.318 [0.227, 0.409] | 0.809 [0.753, 0.858] | 0.475 [0.379, 0.569] | 0.381 [0.290, 0.464] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 37 | 51 | 46 | 116 |
| CNN, mean pool | 28 | 60 | 31 | 131 |
