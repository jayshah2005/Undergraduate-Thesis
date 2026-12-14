# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.572 [0.532, 0.612] | 0.459 [0.402, 0.516] | 0.680 [0.617, 0.734] | 0.577 [0.525, 0.629] | 0.511 [0.464, 0.560] |
| small ResNet, mean pool | 0.592 [0.556, 0.628] | 0.500 [0.443, 0.549] | 0.680 [0.625, 0.734] | 0.598 [0.553, 0.644] | 0.545 [0.500, 0.587] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 56 | 66 | 41 | 87 |
| small ResNet, mean pool | 61 | 61 | 41 | 87 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.648 [0.596, 0.700] | 0.477 [0.398, 0.568] | 0.741 [0.679, 0.802] | 0.500 [0.427, 0.578] | 0.488 [0.414, 0.561] |
| small ResNet, mean pool | 0.628 [0.584, 0.672] | 0.557 [0.489, 0.625] | 0.667 [0.605, 0.728] | 0.476 [0.424, 0.530] | 0.513 [0.458, 0.567] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 42 | 46 | 42 | 120 |
| small ResNet, mean pool | 49 | 39 | 54 | 108 |
