# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.448 [0.408, 0.488] | 0.423 [0.308, 0.538] | 0.451 [0.411, 0.491] | 0.082 [0.059, 0.107] | 0.138 [0.099, 0.178] |
| small ResNet, mean pool | 0.408 [0.364, 0.452] | 0.500 [0.385, 0.615] | 0.397 [0.353, 0.442] | 0.088 [0.066, 0.109] | 0.149 [0.112, 0.185] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 11 | 15 | 123 | 101 |
| small ResNet, mean pool | 13 | 13 | 135 | 89 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.480 [0.436, 0.528] | 0.428 [0.376, 0.480] | 0.597 [0.506, 0.688] | 0.705 [0.654, 0.760] | 0.532 [0.481, 0.581] |
| small ResNet, mean pool | 0.480 [0.440, 0.516] | 0.457 [0.416, 0.503] | 0.532 [0.455, 0.610] | 0.687 [0.645, 0.726] | 0.549 [0.507, 0.588] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 74 | 99 | 31 | 46 |
| small ResNet, mean pool | 79 | 94 | 36 | 41 |
