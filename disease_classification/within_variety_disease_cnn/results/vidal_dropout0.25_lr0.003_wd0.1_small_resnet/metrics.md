# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.328 [0.296, 0.364] | 0.577 [0.500, 0.654] | 0.299 [0.263, 0.335] | 0.087 [0.075, 0.101] | 0.152 [0.130, 0.175] |
| small ResNet, mean pool | 0.560 [0.516, 0.604] | 0.308 [0.192, 0.423] | 0.589 [0.540, 0.634] | 0.080 [0.054, 0.111] | 0.127 [0.084, 0.175] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 15 | 11 | 157 | 67 |
| small ResNet, mean pool | 8 | 18 | 92 | 132 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.460 [0.412, 0.504] | 0.416 [0.364, 0.468] | 0.558 [0.468, 0.636] | 0.679 [0.627, 0.729] | 0.516 [0.464, 0.566] |
| small ResNet, mean pool | 0.560 [0.512, 0.608] | 0.590 [0.532, 0.647] | 0.494 [0.416, 0.571] | 0.723 [0.687, 0.760] | 0.650 [0.602, 0.693] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 72 | 101 | 34 | 43 |
| small ResNet, mean pool | 102 | 71 | 39 | 38 |
