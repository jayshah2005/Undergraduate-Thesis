# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.504 [0.464, 0.544] | 0.231 [0.115, 0.346] | 0.536 [0.491, 0.580] | 0.055 [0.029, 0.082] | 0.088 [0.046, 0.132] |
| CNN, mean pool | 0.624 [0.580, 0.668] | 0.231 [0.192, 0.308] | 0.670 [0.621, 0.714] | 0.075 [0.058, 0.103] | 0.113 [0.089, 0.154] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 6 | 20 | 104 | 120 |
| CNN, mean pool | 6 | 20 | 74 | 150 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.476 [0.432, 0.520] | 0.445 [0.393, 0.497] | 0.545 [0.468, 0.623] | 0.688 [0.642, 0.733] | 0.540 [0.491, 0.587] |
| CNN, mean pool | 0.504 [0.460, 0.548] | 0.480 [0.428, 0.532] | 0.558 [0.481, 0.636] | 0.709 [0.667, 0.752] | 0.572 [0.523, 0.617] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 77 | 96 | 35 | 42 |
| CNN, mean pool | 83 | 90 | 34 | 43 |
