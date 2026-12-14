# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.500 [0.448, 0.548] | 0.346 [0.231, 0.462] | 0.518 [0.460, 0.571] | 0.077 [0.053, 0.105] | 0.126 [0.086, 0.171] |
| small ResNet, mean pool | 0.480 [0.440, 0.520] | 0.346 [0.231, 0.423] | 0.496 [0.455, 0.536] | 0.074 [0.052, 0.093] | 0.122 [0.085, 0.154] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 9 | 17 | 108 | 116 |
| small ResNet, mean pool | 9 | 17 | 113 | 111 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.556 [0.500, 0.608] | 0.561 [0.497, 0.624] | 0.545 [0.455, 0.636] | 0.735 [0.688, 0.779] | 0.636 [0.582, 0.684] |
| small ResNet, mean pool | 0.532 [0.484, 0.580] | 0.532 [0.474, 0.590] | 0.532 [0.455, 0.610] | 0.719 [0.675, 0.759] | 0.611 [0.560, 0.658] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 97 | 76 | 35 | 42 |
| small ResNet, mean pool | 92 | 81 | 36 | 41 |
