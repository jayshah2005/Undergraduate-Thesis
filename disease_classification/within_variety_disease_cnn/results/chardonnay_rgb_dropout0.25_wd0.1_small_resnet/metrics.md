# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.560 [0.520, 0.600] | 0.475 [0.418, 0.533] | 0.641 [0.578, 0.695] | 0.558 [0.509, 0.606] | 0.513 [0.467, 0.558] |
| small ResNet, mean pool | 0.568 [0.528, 0.608] | 0.484 [0.426, 0.541] | 0.648 [0.586, 0.711] | 0.567 [0.519, 0.616] | 0.522 [0.475, 0.566] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58 | 64 | 46 | 82 |
| small ResNet, mean pool | 59 | 63 | 45 | 83 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.632 [0.580, 0.680] | 0.477 [0.398, 0.557] | 0.716 [0.648, 0.778] | 0.477 [0.407, 0.549] | 0.477 [0.407, 0.544] |
| small ResNet, mean pool | 0.640 [0.596, 0.684] | 0.568 [0.500, 0.648] | 0.679 [0.623, 0.729] | 0.490 [0.437, 0.544] | 0.526 [0.470, 0.582] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 42 | 46 | 46 | 116 |
| small ResNet, mean pool | 50 | 38 | 52 | 110 |
