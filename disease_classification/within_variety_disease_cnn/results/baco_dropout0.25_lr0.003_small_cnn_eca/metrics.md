# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.577 [0.564, 0.593] | 0.495 [0.467, 0.533] | 0.638 [0.624, 0.645] | 0.510 [0.495, 0.528] | 0.502 [0.483, 0.528] |
| CNN + ECA, mean pool | 0.573 [0.544, 0.601] | 0.579 [0.533, 0.626] | 0.567 [0.532, 0.596] | 0.504 [0.475, 0.533] | 0.539 [0.506, 0.574] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 53 | 54 | 51 | 90 |
| CNN + ECA, mean pool | 62 | 45 | 61 | 80 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.512 [0.460, 0.565] | 0.519 [0.444, 0.585] | 0.504 [0.434, 0.575] | 0.556 [0.505, 0.608] | 0.536 [0.480, 0.593] |
| CNN + ECA, mean pool | 0.504 [0.460, 0.548] | 0.422 [0.356, 0.489] | 0.602 [0.540, 0.664] | 0.559 [0.505, 0.614] | 0.481 [0.421, 0.541] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 70 | 65 | 56 | 57 |
| CNN + ECA, mean pool | 57 | 78 | 45 | 68 |
