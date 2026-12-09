# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.556 [0.528, 0.589] | 0.542 [0.505, 0.589] | 0.567 [0.525, 0.610] | 0.487 [0.458, 0.520] | 0.513 [0.481, 0.549] |
| CNN, mean pool | 0.528 [0.496, 0.557] | 0.458 [0.411, 0.495] | 0.582 [0.539, 0.624] | 0.454 [0.417, 0.487] | 0.456 [0.415, 0.489] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 58 | 49 | 61 | 80 |
| CNN, mean pool | 49 | 58 | 59 | 82 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.500 [0.452, 0.552] | 0.467 [0.400, 0.533] | 0.540 [0.469, 0.619] | 0.548 [0.496, 0.605] | 0.504 [0.446, 0.561] |
| CNN, mean pool | 0.524 [0.472, 0.581] | 0.519 [0.452, 0.593] | 0.531 [0.460, 0.611] | 0.569 [0.517, 0.627] | 0.543 [0.486, 0.602] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 63 | 72 | 52 | 61 |
| CNN, mean pool | 70 | 65 | 53 | 60 |
