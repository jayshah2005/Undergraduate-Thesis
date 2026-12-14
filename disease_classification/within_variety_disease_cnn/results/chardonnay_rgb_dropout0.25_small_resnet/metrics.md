# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.572 [0.532, 0.612] | 0.467 [0.410, 0.516] | 0.672 [0.609, 0.727] | 0.576 [0.525, 0.626] | 0.516 [0.468, 0.562] |
| small ResNet, mean pool | 0.580 [0.540, 0.620] | 0.500 [0.443, 0.557] | 0.656 [0.602, 0.703] | 0.581 [0.533, 0.629] | 0.537 [0.487, 0.584] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 57 | 65 | 42 | 86 |
| small ResNet, mean pool | 61 | 61 | 44 | 84 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.640 [0.588, 0.692] | 0.489 [0.409, 0.580] | 0.722 [0.660, 0.784] | 0.489 [0.418, 0.563] | 0.489 [0.417, 0.557] |
| small ResNet, mean pool | 0.624 [0.576, 0.672] | 0.545 [0.466, 0.625] | 0.667 [0.605, 0.728] | 0.471 [0.415, 0.529] | 0.505 [0.444, 0.564] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 43 | 45 | 45 | 117 |
| small ResNet, mean pool | 48 | 40 | 54 | 108 |
