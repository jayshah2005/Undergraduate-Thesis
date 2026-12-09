# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.472 [0.428, 0.516] | 0.269 [0.154, 0.423] | 0.496 [0.446, 0.545] | 0.058 [0.032, 0.089] | 0.096 [0.053, 0.147] |
| CNN, mean pool | 0.512 [0.468, 0.552] | 0.308 [0.231, 0.423] | 0.536 [0.491, 0.580] | 0.071 [0.051, 0.094] | 0.116 [0.084, 0.154] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 7 | 19 | 113 | 111 |
| CNN, mean pool | 8 | 18 | 104 | 120 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.476 [0.436, 0.512] | 0.451 [0.405, 0.497] | 0.532 [0.455, 0.598] | 0.684 [0.642, 0.723] | 0.544 [0.502, 0.584] |
| CNN, mean pool | 0.472 [0.436, 0.504] | 0.445 [0.405, 0.486] | 0.532 [0.468, 0.597] | 0.681 [0.647, 0.716] | 0.538 [0.500, 0.573] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 78 | 95 | 36 | 41 |
| CNN, mean pool | 77 | 96 | 36 | 41 |
