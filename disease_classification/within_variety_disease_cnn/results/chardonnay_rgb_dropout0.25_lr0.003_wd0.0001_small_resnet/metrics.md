# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.564 [0.524, 0.600] | 0.500 [0.451, 0.549] | 0.625 [0.570, 0.680] | 0.560 [0.515, 0.602] | 0.528 [0.485, 0.568] |
| small ResNet, mean pool | 0.572 [0.536, 0.608] | 0.492 [0.434, 0.541] | 0.648 [0.594, 0.695] | 0.571 [0.527, 0.613] | 0.529 [0.480, 0.570] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 61 | 61 | 48 | 80 |
| small ResNet, mean pool | 60 | 62 | 45 | 83 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.644 [0.592, 0.692] | 0.432 [0.341, 0.523] | 0.759 [0.698, 0.815] | 0.494 [0.415, 0.578] | 0.461 [0.380, 0.536] |
| small ResNet, mean pool | 0.636 [0.588, 0.684] | 0.432 [0.341, 0.523] | 0.747 [0.685, 0.809] | 0.481 [0.405, 0.563] | 0.455 [0.379, 0.530] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 38 | 50 | 39 | 123 |
| small ResNet, mean pool | 38 | 50 | 41 | 121 |
