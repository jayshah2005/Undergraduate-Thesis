# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.589 [0.560, 0.617] | 0.589 [0.542, 0.636] | 0.589 [0.560, 0.617] | 0.521 [0.492, 0.548] | 0.553 [0.520, 0.587] |
| small ResNet + ECA, mean pool | 0.601 [0.573, 0.629] | 0.626 [0.579, 0.673] | 0.582 [0.546, 0.617] | 0.532 [0.504, 0.560] | 0.575 [0.540, 0.610] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 63 | 44 | 58 | 83 |
| small ResNet + ECA, mean pool | 67 | 40 | 59 | 82 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.520 [0.484, 0.560] | 0.556 [0.496, 0.615] | 0.478 [0.434, 0.531] | 0.560 [0.526, 0.594] | 0.558 [0.513, 0.601] |
| small ResNet + ECA, mean pool | 0.528 [0.476, 0.577] | 0.400 [0.333, 0.467] | 0.681 [0.602, 0.752] | 0.600 [0.529, 0.667] | 0.480 [0.413, 0.542] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 75 | 60 | 59 | 54 |
| small ResNet + ECA, mean pool | 54 | 81 | 36 | 77 |
