# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.560 [0.524, 0.596] | 0.451 [0.402, 0.508] | 0.664 [0.609, 0.711] | 0.561 [0.515, 0.608] | 0.500 [0.454, 0.546] |
| small ResNet, mean pool | 0.584 [0.548, 0.620] | 0.475 [0.418, 0.533] | 0.688 [0.633, 0.734] | 0.592 [0.543, 0.642] | 0.527 [0.479, 0.573] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 55 | 67 | 43 | 85 |
| small ResNet, mean pool | 58 | 64 | 40 | 88 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.644 [0.596, 0.696] | 0.477 [0.398, 0.557] | 0.735 [0.673, 0.796] | 0.494 [0.424, 0.571] | 0.486 [0.415, 0.557] |
| small ResNet, mean pool | 0.608 [0.556, 0.660] | 0.557 [0.466, 0.648] | 0.636 [0.568, 0.704] | 0.454 [0.397, 0.515] | 0.500 [0.436, 0.562] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 42 | 46 | 43 | 119 |
| small ResNet, mean pool | 49 | 39 | 59 | 103 |
