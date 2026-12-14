# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.552 [0.520, 0.585] | 0.561 [0.514, 0.607] | 0.546 [0.504, 0.589] | 0.484 [0.453, 0.516] | 0.519 [0.485, 0.555] |
| small ResNet, mean pool | 0.573 [0.552, 0.593] | 0.505 [0.477, 0.542] | 0.624 [0.596, 0.645] | 0.505 [0.481, 0.528] | 0.505 [0.479, 0.535] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 60 | 47 | 64 | 77 |
| small ResNet, mean pool | 54 | 53 | 53 | 88 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.536 [0.484, 0.589] | 0.356 [0.289, 0.430] | 0.752 [0.673, 0.832] | 0.632 [0.548, 0.720] | 0.455 [0.381, 0.524] |
| small ResNet, mean pool | 0.476 [0.431, 0.524] | 0.437 [0.378, 0.496] | 0.522 [0.451, 0.584] | 0.522 [0.475, 0.573] | 0.476 [0.425, 0.529] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 48 | 87 | 28 | 85 |
| small ResNet, mean pool | 59 | 76 | 54 | 59 |
