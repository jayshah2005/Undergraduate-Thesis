# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.552 [0.516, 0.593] | 0.626 [0.561, 0.682] | 0.496 [0.447, 0.546] | 0.486 [0.452, 0.521] | 0.547 [0.504, 0.587] |
| small ResNet + ECA, mean pool | 0.548 [0.504, 0.593] | 0.598 [0.523, 0.673] | 0.511 [0.447, 0.574] | 0.481 [0.439, 0.523] | 0.533 [0.479, 0.583] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 67 | 40 | 71 | 70 |
| small ResNet + ECA, mean pool | 64 | 43 | 69 | 72 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.472 [0.431, 0.512] | 0.385 [0.333, 0.444] | 0.575 [0.522, 0.637] | 0.520 [0.470, 0.570] | 0.443 [0.391, 0.494] |
| small ResNet + ECA, mean pool | 0.496 [0.456, 0.540] | 0.370 [0.311, 0.430] | 0.646 [0.593, 0.708] | 0.556 [0.500, 0.616] | 0.444 [0.387, 0.500] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 52 | 83 | 48 | 65 |
| small ResNet + ECA, mean pool | 50 | 85 | 40 | 73 |
