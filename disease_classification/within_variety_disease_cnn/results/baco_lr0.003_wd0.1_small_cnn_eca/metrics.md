# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.565 [0.536, 0.593] | 0.570 [0.523, 0.617] | 0.560 [0.525, 0.596] | 0.496 [0.468, 0.525] | 0.530 [0.498, 0.564] |
| CNN + ECA, mean pool | 0.565 [0.556, 0.569] | 0.467 [0.467, 0.467] | 0.638 [0.624, 0.645] | 0.495 [0.485, 0.500] | 0.481 [0.476, 0.483] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 61 | 46 | 62 | 79 |
| CNN + ECA, mean pool | 50 | 57 | 51 | 90 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.548 [0.496, 0.605] | 0.481 [0.407, 0.556] | 0.628 [0.549, 0.708] | 0.607 [0.546, 0.670] | 0.537 [0.472, 0.602] |
| CNN + ECA, mean pool | 0.516 [0.468, 0.565] | 0.452 [0.385, 0.519] | 0.593 [0.522, 0.664] | 0.570 [0.514, 0.629] | 0.504 [0.448, 0.560] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 65 | 70 | 42 | 71 |
| CNN + ECA, mean pool | 61 | 74 | 46 | 67 |
