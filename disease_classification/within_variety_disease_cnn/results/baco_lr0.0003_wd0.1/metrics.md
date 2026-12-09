# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.565 [0.520, 0.605] | 0.673 [0.607, 0.738] | 0.482 [0.426, 0.539] | 0.497 [0.461, 0.533] | 0.571 [0.528, 0.614] |
| CNN, mean pool | 0.552 [0.512, 0.589] | 0.449 [0.393, 0.505] | 0.631 [0.582, 0.681] | 0.480 [0.433, 0.528] | 0.464 [0.416, 0.512] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 72 | 35 | 73 | 68 |
| CNN, mean pool | 48 | 59 | 52 | 89 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.548 [0.496, 0.601] | 0.519 [0.444, 0.593] | 0.584 [0.504, 0.673] | 0.598 [0.542, 0.660] | 0.556 [0.498, 0.612] |
| CNN, mean pool | 0.524 [0.472, 0.577] | 0.407 [0.341, 0.474] | 0.664 [0.593, 0.743] | 0.591 [0.523, 0.663] | 0.482 [0.413, 0.544] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 70 | 65 | 47 | 66 |
| CNN, mean pool | 55 | 80 | 38 | 75 |
