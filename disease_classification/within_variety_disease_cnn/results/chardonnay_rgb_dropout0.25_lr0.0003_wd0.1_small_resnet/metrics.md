# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.556 [0.516, 0.596] | 0.525 [0.467, 0.582] | 0.586 [0.531, 0.641] | 0.547 [0.504, 0.592] | 0.536 [0.489, 0.581] |
| small ResNet, mean pool | 0.568 [0.528, 0.604] | 0.508 [0.451, 0.557] | 0.625 [0.570, 0.680] | 0.564 [0.519, 0.611] | 0.534 [0.489, 0.576] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 64 | 58 | 53 | 75 |
| small ResNet, mean pool | 62 | 60 | 48 | 80 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.636 [0.588, 0.688] | 0.500 [0.420, 0.580] | 0.710 [0.648, 0.772] | 0.484 [0.418, 0.557] | 0.492 [0.425, 0.556] |
| small ResNet, mean pool | 0.620 [0.572, 0.672] | 0.614 [0.534, 0.693] | 0.623 [0.556, 0.691] | 0.470 [0.417, 0.528] | 0.532 [0.474, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 44 | 44 | 47 | 115 |
| small ResNet, mean pool | 54 | 34 | 61 | 101 |
