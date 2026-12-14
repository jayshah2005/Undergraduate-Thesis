# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.548 [0.520, 0.577] | 0.551 [0.505, 0.598] | 0.546 [0.511, 0.582] | 0.480 [0.452, 0.508] | 0.513 [0.480, 0.547] |
| small ResNet, mean pool | 0.536 [0.508, 0.569] | 0.523 [0.486, 0.570] | 0.546 [0.504, 0.589] | 0.467 [0.437, 0.500] | 0.493 [0.463, 0.528] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 59 | 48 | 64 | 77 |
| small ResNet, mean pool | 56 | 51 | 64 | 77 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.516 [0.472, 0.565] | 0.393 [0.333, 0.459] | 0.664 [0.593, 0.735] | 0.582 [0.521, 0.652] | 0.469 [0.407, 0.533] |
| small ResNet, mean pool | 0.569 [0.516, 0.621] | 0.437 [0.363, 0.511] | 0.726 [0.646, 0.796] | 0.656 [0.584, 0.729] | 0.524 [0.455, 0.589] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 53 | 82 | 38 | 75 |
| small ResNet, mean pool | 59 | 76 | 31 | 82 |
