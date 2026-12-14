# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.407 [0.367, 0.452] | 0.346 [0.290, 0.402] | 0.454 [0.397, 0.511] | 0.325 [0.282, 0.368] | 0.335 [0.284, 0.384] |
| small ResNet, mean pool | 0.552 [0.520, 0.585] | 0.439 [0.393, 0.486] | 0.638 [0.596, 0.681] | 0.480 [0.437, 0.520] | 0.459 [0.418, 0.495] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 37 | 70 | 77 | 64 |
| small ResNet, mean pool | 47 | 60 | 51 | 90 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.508 [0.464, 0.556] | 0.385 [0.326, 0.444] | 0.655 [0.584, 0.726] | 0.571 [0.510, 0.640] | 0.460 [0.400, 0.519] |
| small ResNet, mean pool | 0.524 [0.476, 0.573] | 0.430 [0.363, 0.496] | 0.637 [0.566, 0.708] | 0.586 [0.526, 0.650] | 0.496 [0.436, 0.554] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 52 | 83 | 39 | 74 |
| small ResNet, mean pool | 58 | 77 | 41 | 72 |
