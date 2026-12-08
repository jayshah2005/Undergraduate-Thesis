# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.588 [0.568, 0.607] | 0.624 [0.592, 0.651] | 0.570 [0.546, 0.594] | 0.429 [0.410, 0.446] | 0.508 [0.487, 0.528] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 159 | 96 | 212 | 281 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.676 [0.657, 0.694] | 0.637 [0.612, 0.661] | 0.745 [0.715, 0.773] | 0.815 [0.796, 0.834] | 0.715 [0.696, 0.733] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 406 | 231 | 92 | 269 |
