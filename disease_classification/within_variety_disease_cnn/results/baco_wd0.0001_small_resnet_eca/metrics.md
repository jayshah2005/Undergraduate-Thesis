# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.569 [0.552, 0.585] | 0.486 [0.467, 0.514] | 0.631 [0.610, 0.645] | 0.500 [0.481, 0.519] | 0.493 [0.476, 0.514] |
| small ResNet + ECA, mean pool | 0.524 [0.492, 0.556] | 0.533 [0.495, 0.579] | 0.518 [0.468, 0.567] | 0.456 [0.424, 0.489] | 0.491 [0.459, 0.528] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 52 | 55 | 52 | 89 |
| small ResNet + ECA, mean pool | 57 | 50 | 68 | 73 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.472 [0.423, 0.520] | 0.430 [0.370, 0.504] | 0.522 [0.442, 0.602] | 0.518 [0.464, 0.574] | 0.470 [0.413, 0.527] |
| small ResNet + ECA, mean pool | 0.488 [0.435, 0.540] | 0.415 [0.341, 0.481] | 0.575 [0.504, 0.646] | 0.538 [0.475, 0.602] | 0.469 [0.402, 0.530] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 58 | 77 | 54 | 59 |
| small ResNet + ECA, mean pool | 56 | 79 | 48 | 65 |
