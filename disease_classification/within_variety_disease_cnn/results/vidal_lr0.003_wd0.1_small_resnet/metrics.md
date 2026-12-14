# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.476 [0.428, 0.524] | 0.500 [0.385, 0.615] | 0.473 [0.424, 0.522] | 0.099 [0.077, 0.121] | 0.166 [0.129, 0.203] |
| small ResNet, mean pool | 0.432 [0.384, 0.480] | 0.423 [0.308, 0.538] | 0.433 [0.384, 0.482] | 0.080 [0.056, 0.103] | 0.134 [0.095, 0.173] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 13 | 13 | 118 | 106 |
| small ResNet, mean pool | 11 | 15 | 127 | 97 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.544 [0.500, 0.588] | 0.578 [0.526, 0.636] | 0.468 [0.403, 0.532] | 0.709 [0.676, 0.741] | 0.637 [0.592, 0.677] |
| small ResNet, mean pool | 0.488 [0.440, 0.532] | 0.451 [0.393, 0.509] | 0.571 [0.494, 0.636] | 0.703 [0.655, 0.745] | 0.549 [0.496, 0.599] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 100 | 73 | 41 | 36 |
| small ResNet, mean pool | 78 | 95 | 33 | 44 |
