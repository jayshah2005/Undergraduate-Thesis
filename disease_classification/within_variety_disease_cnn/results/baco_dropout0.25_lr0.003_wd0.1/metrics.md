# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.601 [0.573, 0.625] | 0.626 [0.579, 0.673] | 0.582 [0.553, 0.610] | 0.532 [0.504, 0.557] | 0.575 [0.541, 0.604] |
| CNN, mean pool | 0.601 [0.569, 0.633] | 0.617 [0.561, 0.664] | 0.589 [0.553, 0.631] | 0.532 [0.500, 0.565] | 0.571 [0.534, 0.608] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 67 | 40 | 59 | 82 |
| CNN, mean pool | 66 | 41 | 58 | 83 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.496 [0.452, 0.544] | 0.489 [0.422, 0.556] | 0.504 [0.442, 0.566] | 0.541 [0.496, 0.588] | 0.514 [0.458, 0.570] |
| CNN, mean pool | 0.508 [0.452, 0.560] | 0.385 [0.311, 0.467] | 0.655 [0.575, 0.735] | 0.571 [0.495, 0.643] | 0.460 [0.386, 0.532] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 66 | 69 | 56 | 57 |
| CNN, mean pool | 52 | 83 | 39 | 74 |
