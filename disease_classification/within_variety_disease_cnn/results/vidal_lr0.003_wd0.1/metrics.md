# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.448 [0.396, 0.496] | 0.423 [0.308, 0.538] | 0.451 [0.397, 0.500] | 0.082 [0.060, 0.103] | 0.138 [0.101, 0.172] |
| CNN, mean pool | 0.496 [0.444, 0.552] | 0.500 [0.385, 0.615] | 0.496 [0.442, 0.554] | 0.103 [0.078, 0.128] | 0.171 [0.130, 0.212] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 11 | 15 | 123 | 101 |
| CNN, mean pool | 13 | 13 | 113 | 111 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.492 [0.444, 0.540] | 0.462 [0.405, 0.520] | 0.558 [0.481, 0.636] | 0.702 [0.652, 0.745] | 0.557 [0.504, 0.608] |
| CNN, mean pool | 0.508 [0.464, 0.548] | 0.491 [0.445, 0.538] | 0.545 [0.468, 0.623] | 0.708 [0.661, 0.750] | 0.580 [0.535, 0.622] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 80 | 93 | 34 | 43 |
| CNN, mean pool | 85 | 88 | 35 | 42 |
