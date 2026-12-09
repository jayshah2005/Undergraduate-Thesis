# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.593 [0.569, 0.617] | 0.561 [0.514, 0.607] | 0.617 [0.589, 0.638] | 0.526 [0.500, 0.553] | 0.543 [0.511, 0.578] |
| CNN, mean pool | 0.569 [0.544, 0.589] | 0.449 [0.421, 0.467] | 0.660 [0.624, 0.695] | 0.500 [0.471, 0.529] | 0.473 [0.449, 0.493] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 60 | 47 | 54 | 87 |
| CNN, mean pool | 48 | 59 | 48 | 93 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.496 [0.460, 0.536] | 0.489 [0.437, 0.541] | 0.504 [0.442, 0.558] | 0.541 [0.504, 0.580] | 0.514 [0.471, 0.555] |
| CNN, mean pool | 0.512 [0.472, 0.548] | 0.370 [0.319, 0.422] | 0.681 [0.619, 0.743] | 0.581 [0.523, 0.639] | 0.452 [0.400, 0.502] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 66 | 69 | 56 | 57 |
| CNN, mean pool | 50 | 85 | 36 | 77 |
