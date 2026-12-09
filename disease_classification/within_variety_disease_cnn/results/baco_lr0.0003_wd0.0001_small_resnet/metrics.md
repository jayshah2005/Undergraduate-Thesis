# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.569 [0.532, 0.609] | 0.542 [0.486, 0.607] | 0.589 [0.546, 0.638] | 0.500 [0.461, 0.543] | 0.520 [0.475, 0.569] |
| small ResNet, mean pool | 0.544 [0.504, 0.585] | 0.692 [0.636, 0.738] | 0.433 [0.376, 0.489] | 0.481 [0.450, 0.514] | 0.567 [0.531, 0.603] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58 | 49 | 58 | 83 |
| small ResNet, mean pool | 74 | 33 | 80 | 61 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.524 [0.480, 0.573] | 0.437 [0.378, 0.496] | 0.628 [0.558, 0.699] | 0.584 [0.528, 0.642] | 0.500 [0.443, 0.555] |
| small ResNet, mean pool | 0.512 [0.472, 0.552] | 0.570 [0.526, 0.622] | 0.442 [0.381, 0.504] | 0.550 [0.515, 0.587] | 0.560 [0.522, 0.600] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 59 | 76 | 42 | 71 |
| small ResNet, mean pool | 77 | 58 | 63 | 50 |
