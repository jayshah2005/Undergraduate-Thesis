# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.552 [0.528, 0.581] | 0.542 [0.505, 0.589] | 0.560 [0.525, 0.596] | 0.483 [0.457, 0.512] | 0.511 [0.480, 0.544] |
| small ResNet + ECA, mean pool | 0.556 [0.516, 0.597] | 0.542 [0.477, 0.607] | 0.567 [0.518, 0.617] | 0.487 [0.445, 0.528] | 0.513 [0.462, 0.561] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 58 | 49 | 62 | 79 |
| small ResNet + ECA, mean pool | 58 | 49 | 61 | 80 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.496 [0.448, 0.540] | 0.385 [0.319, 0.444] | 0.628 [0.558, 0.699] | 0.553 [0.489, 0.614] | 0.454 [0.391, 0.511] |
| small ResNet + ECA, mean pool | 0.508 [0.464, 0.552] | 0.489 [0.422, 0.556] | 0.531 [0.478, 0.593] | 0.555 [0.510, 0.598] | 0.520 [0.466, 0.569] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 52 | 83 | 42 | 71 |
| small ResNet + ECA, mean pool | 66 | 69 | 53 | 60 |
