# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.604 [0.586, 0.623] | 0.659 [0.627, 0.690] | 0.576 [0.552, 0.600] | 0.446 [0.428, 0.464] | 0.532 [0.511, 0.552] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 168 | 87 | 209 | 284 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.668 [0.650, 0.685] | 0.631 [0.609, 0.653] | 0.734 [0.706, 0.765] | 0.807 [0.790, 0.826] | 0.708 [0.691, 0.725] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 402 | 235 | 96 | 265 |
