# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.569 [0.532, 0.605] | 0.533 [0.477, 0.589] | 0.596 [0.553, 0.638] | 0.500 [0.462, 0.540] | 0.516 [0.471, 0.560] |
| small ResNet + ECA, mean pool | 0.565 [0.528, 0.605] | 0.692 [0.645, 0.738] | 0.468 [0.411, 0.525] | 0.497 [0.466, 0.530] | 0.578 [0.543, 0.611] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 57 | 50 | 57 | 84 |
| small ResNet + ECA, mean pool | 74 | 33 | 75 | 66 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.484 [0.448, 0.520] | 0.437 [0.385, 0.489] | 0.540 [0.495, 0.593] | 0.532 [0.491, 0.570] | 0.480 [0.435, 0.521] |
| small ResNet + ECA, mean pool | 0.492 [0.448, 0.536] | 0.333 [0.274, 0.393] | 0.681 [0.619, 0.752] | 0.556 [0.487, 0.626] | 0.417 [0.355, 0.477] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 59 | 76 | 52 | 61 |
| small ResNet + ECA, mean pool | 45 | 90 | 36 | 77 |
