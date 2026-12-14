# Disease CNN: small ResNet, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.376 [0.348, 0.404] | 0.538 [0.462, 0.615] | 0.357 [0.326, 0.388] | 0.089 [0.076, 0.104] | 0.152 [0.130, 0.178] |
| small ResNet, mean pool | 0.460 [0.424, 0.492] | 0.385 [0.308, 0.462] | 0.469 [0.433, 0.504] | 0.078 [0.061, 0.093] | 0.129 [0.101, 0.155] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 14 | 12 | 144 | 80 |
| small ResNet, mean pool | 10 | 16 | 119 | 105 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.488 [0.448, 0.528] | 0.457 [0.410, 0.503] | 0.558 [0.468, 0.649] | 0.699 [0.655, 0.748] | 0.552 [0.507, 0.596] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 79 | 94 | 34 | 43 |
