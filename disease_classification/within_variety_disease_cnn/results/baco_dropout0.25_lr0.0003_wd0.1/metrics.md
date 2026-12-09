# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.593 [0.560, 0.625] | 0.505 [0.467, 0.551] | 0.660 [0.617, 0.702] | 0.529 [0.491, 0.570] | 0.517 [0.483, 0.552] |
| CNN, mean pool | 0.528 [0.496, 0.556] | 0.477 [0.439, 0.514] | 0.567 [0.525, 0.610] | 0.455 [0.423, 0.486] | 0.466 [0.432, 0.493] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 54 | 53 | 48 | 93 |
| CNN, mean pool | 51 | 56 | 61 | 80 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.504 [0.456, 0.556] | 0.496 [0.430, 0.563] | 0.513 [0.442, 0.593] | 0.549 [0.500, 0.600] | 0.521 [0.467, 0.577] |
| CNN, mean pool | 0.500 [0.448, 0.556] | 0.467 [0.393, 0.541] | 0.540 [0.469, 0.619] | 0.548 [0.491, 0.608] | 0.504 [0.439, 0.567] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 67 | 68 | 55 | 58 |
| CNN, mean pool | 63 | 72 | 52 | 61 |
