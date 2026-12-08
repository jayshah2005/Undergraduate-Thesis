# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.596 [0.575, 0.616] | 0.643 [0.612, 0.675] | 0.572 [0.544, 0.600] | 0.437 [0.417, 0.457] | 0.521 [0.498, 0.542] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 164 | 91 | 211 | 282 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.670 [0.652, 0.688] | 0.617 [0.595, 0.639] | 0.765 [0.737, 0.795] | 0.822 [0.803, 0.842] | 0.705 [0.686, 0.722] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 393 | 244 | 85 | 276 |
