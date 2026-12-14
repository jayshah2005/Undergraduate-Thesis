# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.536 [0.492, 0.585] | 0.626 [0.561, 0.701] | 0.468 [0.404, 0.532] | 0.472 [0.434, 0.514] | 0.538 [0.490, 0.587] |
| small ResNet + ECA, mean pool | 0.520 [0.484, 0.560] | 0.710 [0.664, 0.757] | 0.376 [0.319, 0.433] | 0.463 [0.437, 0.494] | 0.561 [0.528, 0.596] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 67 | 40 | 75 | 66 |
| small ResNet + ECA, mean pool | 76 | 31 | 88 | 53 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.468 [0.423, 0.512] | 0.304 [0.244, 0.363] | 0.664 [0.602, 0.726] | 0.519 [0.448, 0.588] | 0.383 [0.317, 0.447] |
| small ResNet + ECA, mean pool | 0.508 [0.464, 0.556] | 0.393 [0.326, 0.459] | 0.646 [0.584, 0.708] | 0.570 [0.511, 0.632] | 0.465 [0.402, 0.526] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 41 | 94 | 38 | 75 |
| small ResNet + ECA, mean pool | 53 | 82 | 40 | 73 |
