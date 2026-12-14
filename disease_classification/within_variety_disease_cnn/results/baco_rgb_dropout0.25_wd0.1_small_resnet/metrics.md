# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.552 [0.532, 0.569] | 0.477 [0.467, 0.495] | 0.610 [0.582, 0.638] | 0.481 [0.459, 0.500] | 0.479 [0.465, 0.498] |
| small ResNet, mean pool | 0.581 [0.573, 0.585] | 0.720 [0.720, 0.720] | 0.475 [0.461, 0.482] | 0.510 [0.503, 0.513] | 0.597 [0.592, 0.599] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 51 | 56 | 55 | 86 |
| small ResNet, mean pool | 77 | 30 | 74 | 67 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.524 [0.484, 0.569] | 0.393 [0.333, 0.452] | 0.681 [0.611, 0.752] | 0.596 [0.538, 0.662] | 0.473 [0.419, 0.529] |
| small ResNet, mean pool | 0.536 [0.492, 0.589] | 0.407 [0.348, 0.474] | 0.690 [0.619, 0.761] | 0.611 [0.548, 0.681] | 0.489 [0.429, 0.551] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 53 | 82 | 36 | 77 |
| small ResNet, mean pool | 55 | 80 | 35 | 78 |
