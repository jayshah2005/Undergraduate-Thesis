# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.577 [0.548, 0.605] | 0.682 [0.636, 0.729] | 0.496 [0.468, 0.532] | 0.507 [0.483, 0.532] | 0.582 [0.551, 0.612] |
| CNN + ECA, mean pool | 0.569 [0.556, 0.581] | 0.477 [0.467, 0.495] | 0.638 [0.624, 0.645] | 0.500 [0.485, 0.514] | 0.488 [0.476, 0.505] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 73 | 34 | 71 | 70 |
| CNN + ECA, mean pool | 51 | 56 | 51 | 90 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.480 [0.427, 0.532] | 0.385 [0.319, 0.452] | 0.593 [0.513, 0.681] | 0.531 [0.462, 0.602] | 0.446 [0.381, 0.509] |
| CNN + ECA, mean pool | 0.480 [0.431, 0.528] | 0.289 [0.222, 0.356] | 0.708 [0.628, 0.788] | 0.542 [0.456, 0.629] | 0.377 [0.305, 0.447] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 52 | 83 | 46 | 67 |
| CNN + ECA, mean pool | 39 | 96 | 33 | 80 |
