# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.592 [0.544, 0.636] | 0.308 [0.192, 0.423] | 0.625 [0.576, 0.670] | 0.087 [0.059, 0.121] | 0.136 [0.092, 0.189] |
| small ResNet, mean pool | 0.484 [0.440, 0.528] | 0.423 [0.269, 0.577] | 0.491 [0.442, 0.540] | 0.088 [0.059, 0.116] | 0.146 [0.097, 0.192] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 8 | 18 | 84 | 140 |
| small ResNet, mean pool | 11 | 15 | 114 | 110 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.504 [0.452, 0.548] | 0.497 [0.439, 0.555] | 0.519 [0.429, 0.610] | 0.699 [0.651, 0.744] | 0.581 [0.529, 0.627] |
| small ResNet, mean pool | 0.544 [0.492, 0.596] | 0.503 [0.439, 0.572] | 0.636 [0.545, 0.727] | 0.757 [0.704, 0.808] | 0.604 [0.547, 0.660] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 86 | 87 | 37 | 40 |
| small ResNet, mean pool | 87 | 86 | 28 | 49 |
