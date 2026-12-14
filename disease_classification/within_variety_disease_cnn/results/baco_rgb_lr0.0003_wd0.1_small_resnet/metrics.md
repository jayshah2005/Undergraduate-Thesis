# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.419 [0.387, 0.456] | 0.318 [0.271, 0.374] | 0.496 [0.447, 0.546] | 0.324 [0.284, 0.365] | 0.321 [0.278, 0.367] |
| small ResNet, mean pool | 0.540 [0.504, 0.573] | 0.411 [0.364, 0.458] | 0.638 [0.596, 0.688] | 0.463 [0.418, 0.506] | 0.436 [0.390, 0.478] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 34 | 73 | 71 | 70 |
| small ResNet, mean pool | 44 | 63 | 51 | 90 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.500 [0.452, 0.548] | 0.370 [0.311, 0.437] | 0.655 [0.584, 0.726] | 0.562 [0.495, 0.629] | 0.446 [0.385, 0.507] |
| small ResNet, mean pool | 0.524 [0.476, 0.577] | 0.430 [0.363, 0.496] | 0.637 [0.566, 0.708] | 0.586 [0.527, 0.649] | 0.496 [0.438, 0.557] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 50 | 85 | 39 | 74 |
| small ResNet, mean pool | 58 | 77 | 41 | 72 |
