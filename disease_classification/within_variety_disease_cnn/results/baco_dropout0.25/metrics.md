# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.524 [0.492, 0.552] | 0.505 [0.477, 0.542] | 0.539 [0.489, 0.582] | 0.454 [0.425, 0.483] | 0.478 [0.451, 0.504] |
| CNN, mean pool | 0.589 [0.560, 0.617] | 0.598 [0.542, 0.654] | 0.582 [0.546, 0.617] | 0.520 [0.492, 0.550] | 0.557 [0.520, 0.595] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 54 | 53 | 65 | 76 |
| CNN, mean pool | 64 | 43 | 59 | 82 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.476 [0.423, 0.528] | 0.489 [0.422, 0.563] | 0.460 [0.389, 0.531] | 0.520 [0.469, 0.570] | 0.504 [0.445, 0.562] |
| CNN, mean pool | 0.500 [0.460, 0.540] | 0.533 [0.481, 0.585] | 0.460 [0.407, 0.522] | 0.541 [0.504, 0.579] | 0.537 [0.498, 0.577] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 66 | 69 | 61 | 52 |
| CNN, mean pool | 72 | 63 | 61 | 52 |
