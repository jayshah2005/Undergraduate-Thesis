# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.444 [0.416, 0.476] | 0.308 [0.231, 0.385] | 0.460 [0.429, 0.491] | 0.062 [0.045, 0.080] | 0.103 [0.076, 0.132] |
| small ResNet, mean pool | 0.432 [0.380, 0.480] | 0.423 [0.307, 0.538] | 0.433 [0.379, 0.487] | 0.080 [0.055, 0.104] | 0.134 [0.092, 0.175] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 8 | 18 | 121 | 103 |
| small ResNet, mean pool | 11 | 15 | 127 | 97 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.504 [0.456, 0.552] | 0.468 [0.405, 0.526] | 0.584 [0.506, 0.662] | 0.717 [0.667, 0.761] | 0.566 [0.511, 0.619] |
| small ResNet, mean pool | 0.540 [0.492, 0.588] | 0.555 [0.497, 0.613] | 0.506 [0.416, 0.597] | 0.716 [0.674, 0.758] | 0.625 [0.576, 0.673] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 81 | 92 | 32 | 45 |
| small ResNet, mean pool | 96 | 77 | 38 | 39 |
