# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.552 [0.520, 0.584] | 0.566 [0.525, 0.607] | 0.539 [0.484, 0.586] | 0.539 [0.507, 0.571] | 0.552 [0.518, 0.584] |
| small ResNet + ECA, mean pool | 0.564 [0.528, 0.596] | 0.574 [0.533, 0.615] | 0.555 [0.500, 0.609] | 0.551 [0.516, 0.587] | 0.562 [0.530, 0.593] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69 | 53 | 59 | 69 |
| small ResNet + ECA, mean pool | 70 | 52 | 57 | 71 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.496 [0.452, 0.540] | 0.511 [0.443, 0.580] | 0.488 [0.432, 0.543] | 0.352 [0.310, 0.391] | 0.417 [0.364, 0.465] |
| small ResNet + ECA, mean pool | 0.632 [0.584, 0.680] | 0.398 [0.307, 0.489] | 0.759 [0.704, 0.815] | 0.473 [0.392, 0.556] | 0.432 [0.344, 0.512] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 45 | 43 | 83 | 79 |
| small ResNet + ECA, mean pool | 35 | 53 | 39 | 123 |
