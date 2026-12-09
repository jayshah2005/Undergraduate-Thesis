# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.589 [0.552, 0.625] | 0.598 [0.542, 0.654] | 0.582 [0.539, 0.624] | 0.520 [0.484, 0.556] | 0.557 [0.515, 0.596] |
| CNN, mean pool | 0.581 [0.552, 0.609] | 0.607 [0.561, 0.654] | 0.560 [0.525, 0.596] | 0.512 [0.484, 0.539] | 0.556 [0.524, 0.588] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 64 | 43 | 59 | 82 |
| CNN, mean pool | 65 | 42 | 62 | 79 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.504 [0.460, 0.552] | 0.422 [0.356, 0.489] | 0.602 [0.540, 0.673] | 0.559 [0.505, 0.616] | 0.481 [0.421, 0.540] |
| CNN, mean pool | 0.500 [0.448, 0.552] | 0.444 [0.370, 0.519] | 0.566 [0.487, 0.637] | 0.550 [0.491, 0.610] | 0.492 [0.426, 0.554] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 57 | 78 | 45 | 68 |
| CNN, mean pool | 60 | 75 | 49 | 64 |
