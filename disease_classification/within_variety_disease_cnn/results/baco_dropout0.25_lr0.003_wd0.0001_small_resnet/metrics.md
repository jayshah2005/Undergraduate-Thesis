# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.577 [0.544, 0.609] | 0.570 [0.523, 0.626] | 0.582 [0.532, 0.631] | 0.508 [0.474, 0.544] | 0.537 [0.502, 0.575] |
| small ResNet, mean pool | 0.552 [0.532, 0.573] | 0.486 [0.467, 0.514] | 0.603 [0.567, 0.631] | 0.481 [0.459, 0.505] | 0.484 [0.465, 0.507] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 61 | 46 | 59 | 82 |
| small ResNet, mean pool | 52 | 55 | 56 | 85 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.504 [0.460, 0.552] | 0.274 [0.215, 0.333] | 0.779 [0.708, 0.850] | 0.597 [0.509, 0.691] | 0.376 [0.304, 0.444] |
| small ResNet, mean pool | 0.480 [0.440, 0.524] | 0.563 [0.504, 0.630] | 0.381 [0.319, 0.442] | 0.521 [0.485, 0.559] | 0.541 [0.494, 0.589] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 37 | 98 | 25 | 88 |
| small ResNet, mean pool | 76 | 59 | 70 | 43 |
