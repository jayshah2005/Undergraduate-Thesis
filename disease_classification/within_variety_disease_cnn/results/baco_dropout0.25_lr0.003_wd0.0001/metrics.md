# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.589 [0.560, 0.621] | 0.561 [0.514, 0.608] | 0.610 [0.567, 0.652] | 0.522 [0.491, 0.555] | 0.541 [0.505, 0.579] |
| CNN, mean pool | 0.573 [0.552, 0.593] | 0.467 [0.439, 0.495] | 0.652 [0.624, 0.681] | 0.505 [0.480, 0.531] | 0.485 [0.461, 0.505] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 60 | 47 | 55 | 86 |
| CNN, mean pool | 50 | 57 | 49 | 92 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.492 [0.440, 0.544] | 0.452 [0.385, 0.526] | 0.540 [0.469, 0.611] | 0.540 [0.483, 0.597] | 0.492 [0.431, 0.553] |
| CNN, mean pool | 0.500 [0.452, 0.548] | 0.400 [0.326, 0.467] | 0.619 [0.540, 0.690] | 0.557 [0.494, 0.622] | 0.466 [0.398, 0.527] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 61 | 74 | 52 | 61 |
| CNN, mean pool | 54 | 81 | 43 | 70 |
