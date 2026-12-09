# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.552 [0.512, 0.592] | 0.508 [0.451, 0.557] | 0.594 [0.539, 0.648] | 0.544 [0.500, 0.589] | 0.525 [0.481, 0.567] |
| small ResNet, mean pool | 0.564 [0.528, 0.596] | 0.574 [0.533, 0.615] | 0.555 [0.508, 0.602] | 0.551 [0.517, 0.585] | 0.562 [0.528, 0.593] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 62 | 60 | 52 | 76 |
| small ResNet, mean pool | 70 | 52 | 57 | 71 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.616 [0.572, 0.660] | 0.409 [0.318, 0.489] | 0.728 [0.673, 0.778] | 0.450 [0.379, 0.519] | 0.429 [0.351, 0.500] |
| small ResNet, mean pool | 0.572 [0.520, 0.628] | 0.420 [0.330, 0.511] | 0.654 [0.586, 0.722] | 0.398 [0.330, 0.469] | 0.409 [0.333, 0.480] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 36 | 52 | 44 | 118 |
| small ResNet, mean pool | 37 | 51 | 56 | 106 |
