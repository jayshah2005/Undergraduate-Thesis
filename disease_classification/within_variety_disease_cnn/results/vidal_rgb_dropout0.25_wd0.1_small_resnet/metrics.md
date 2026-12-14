# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.484 [0.452, 0.516] | 0.269 [0.192, 0.385] | 0.509 [0.473, 0.540] | 0.060 [0.042, 0.083] | 0.098 [0.069, 0.136] |
| small ResNet, mean pool | 0.416 [0.372, 0.456] | 0.500 [0.385, 0.615] | 0.406 [0.362, 0.451] | 0.089 [0.066, 0.110] | 0.151 [0.112, 0.187] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 7 | 19 | 110 | 114 |
| small ResNet, mean pool | 13 | 13 | 133 | 91 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.472 [0.428, 0.516] | 0.439 [0.387, 0.491] | 0.545 [0.455, 0.636] | 0.685 [0.636, 0.734] | 0.535 [0.489, 0.582] |
| small ResNet, mean pool | 0.496 [0.452, 0.536] | 0.486 [0.439, 0.532] | 0.519 [0.442, 0.597] | 0.694 [0.653, 0.736] | 0.571 [0.528, 0.611] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 76 | 97 | 35 | 42 |
| small ResNet, mean pool | 84 | 89 | 37 | 40 |
