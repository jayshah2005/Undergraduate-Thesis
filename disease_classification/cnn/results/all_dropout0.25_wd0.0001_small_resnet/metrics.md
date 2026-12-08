# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.626 [0.607, 0.646] | 0.631 [0.600, 0.663] | 0.623 [0.596, 0.647] | 0.464 [0.444, 0.485] | 0.535 [0.513, 0.557] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 161 | 94 | 186 | 307 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.684 [0.667, 0.700] | 0.648 [0.625, 0.670] | 0.748 [0.723, 0.776] | 0.819 [0.803, 0.836] | 0.724 [0.706, 0.740] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 413 | 224 | 91 | 270 |
