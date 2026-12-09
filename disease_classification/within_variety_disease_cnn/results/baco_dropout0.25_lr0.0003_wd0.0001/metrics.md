# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.585 [0.560, 0.613] | 0.542 [0.495, 0.589] | 0.617 [0.589, 0.645] | 0.518 [0.491, 0.548] | 0.530 [0.498, 0.568] |
| CNN, mean pool | 0.524 [0.492, 0.556] | 0.458 [0.411, 0.495] | 0.574 [0.525, 0.617] | 0.450 [0.413, 0.485] | 0.454 [0.413, 0.486] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 58 | 49 | 54 | 87 |
| CNN, mean pool | 49 | 58 | 60 | 81 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.496 [0.448, 0.548] | 0.459 [0.393, 0.533] | 0.540 [0.469, 0.619] | 0.544 [0.491, 0.600] | 0.498 [0.439, 0.556] |
| CNN, mean pool | 0.488 [0.435, 0.544] | 0.459 [0.393, 0.533] | 0.522 [0.451, 0.593] | 0.534 [0.477, 0.594] | 0.494 [0.432, 0.556] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 62 | 73 | 52 | 61 |
| CNN, mean pool | 62 | 73 | 54 | 59 |
