# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.608 [0.590, 0.627] | 0.643 [0.612, 0.675] | 0.590 [0.566, 0.615] | 0.448 [0.430, 0.467] | 0.528 [0.508, 0.549] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 164 | 91 | 202 | 291 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.675 [0.657, 0.692] | 0.633 [0.609, 0.655] | 0.751 [0.723, 0.781] | 0.817 [0.800, 0.836] | 0.713 [0.695, 0.730] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 403 | 234 | 90 | 271 |
