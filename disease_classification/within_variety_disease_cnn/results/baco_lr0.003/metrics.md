# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.536 [0.504, 0.569] | 0.542 [0.495, 0.589] | 0.532 [0.482, 0.574] | 0.468 [0.436, 0.500] | 0.502 [0.470, 0.538] |
| CNN, mean pool | 0.524 [0.484, 0.560] | 0.477 [0.430, 0.533] | 0.560 [0.504, 0.610] | 0.451 [0.411, 0.491] | 0.464 [0.422, 0.507] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 58 | 49 | 66 | 75 |
| CNN, mean pool | 51 | 56 | 62 | 79 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.492 [0.448, 0.536] | 0.467 [0.400, 0.526] | 0.522 [0.460, 0.584] | 0.538 [0.492, 0.584] | 0.500 [0.446, 0.552] |
| CNN, mean pool | 0.520 [0.464, 0.577] | 0.481 [0.407, 0.563] | 0.566 [0.487, 0.646] | 0.570 [0.509, 0.633] | 0.522 [0.456, 0.586] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 63 | 72 | 54 | 59 |
| CNN, mean pool | 65 | 70 | 49 | 64 |
