# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.565 [0.544, 0.589] | 0.495 [0.467, 0.533] | 0.617 [0.582, 0.645] | 0.495 [0.472, 0.522] | 0.495 [0.474, 0.523] |
| small ResNet, mean pool | 0.569 [0.532, 0.605] | 0.542 [0.477, 0.598] | 0.589 [0.539, 0.638] | 0.500 [0.459, 0.540] | 0.520 [0.469, 0.566] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 53 | 54 | 54 | 87 |
| small ResNet, mean pool | 58 | 49 | 58 | 83 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.492 [0.452, 0.536] | 0.385 [0.333, 0.437] | 0.619 [0.558, 0.681] | 0.547 [0.495, 0.602] | 0.452 [0.400, 0.504] |
| small ResNet, mean pool | 0.532 [0.488, 0.581] | 0.637 [0.578, 0.696] | 0.407 [0.336, 0.478] | 0.562 [0.526, 0.601] | 0.597 [0.555, 0.640] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 52 | 83 | 43 | 70 |
| small ResNet, mean pool | 86 | 49 | 67 | 46 |
