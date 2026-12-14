# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.568 [0.532, 0.608] | 0.467 [0.410, 0.525] | 0.664 [0.609, 0.719] | 0.570 [0.523, 0.619] | 0.514 [0.464, 0.560] |
| small ResNet, mean pool | 0.584 [0.548, 0.620] | 0.467 [0.410, 0.525] | 0.695 [0.648, 0.742] | 0.594 [0.544, 0.642] | 0.523 [0.474, 0.569] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 57 | 65 | 43 | 85 |
| small ResNet, mean pool | 57 | 65 | 39 | 89 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.624 [0.572, 0.672] | 0.511 [0.432, 0.591] | 0.685 [0.617, 0.747] | 0.469 [0.408, 0.534] | 0.489 [0.429, 0.548] |
| small ResNet, mean pool | 0.636 [0.584, 0.688] | 0.489 [0.409, 0.568] | 0.716 [0.648, 0.778] | 0.483 [0.416, 0.557] | 0.486 [0.421, 0.553] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 45 | 43 | 51 | 111 |
| small ResNet, mean pool | 43 | 45 | 46 | 116 |
