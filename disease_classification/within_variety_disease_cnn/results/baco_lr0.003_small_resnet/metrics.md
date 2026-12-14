# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.573 [0.552, 0.593] | 0.514 [0.477, 0.551] | 0.617 [0.589, 0.638] | 0.505 [0.481, 0.528] | 0.509 [0.484, 0.539] |
| small ResNet, mean pool | 0.589 [0.569, 0.609] | 0.692 [0.664, 0.720] | 0.511 [0.489, 0.539] | 0.517 [0.500, 0.535] | 0.592 [0.571, 0.611] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 55 | 52 | 54 | 87 |
| small ResNet, mean pool | 74 | 33 | 69 | 72 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.552 [0.516, 0.589] | 0.385 [0.333, 0.437] | 0.752 [0.699, 0.805] | 0.650 [0.593, 0.706] | 0.484 [0.432, 0.535] |
| small ResNet, mean pool | 0.504 [0.456, 0.548] | 0.504 [0.437, 0.570] | 0.504 [0.434, 0.575] | 0.548 [0.500, 0.597] | 0.525 [0.469, 0.577] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 52 | 83 | 28 | 85 |
| small ResNet, mean pool | 68 | 67 | 56 | 57 |
