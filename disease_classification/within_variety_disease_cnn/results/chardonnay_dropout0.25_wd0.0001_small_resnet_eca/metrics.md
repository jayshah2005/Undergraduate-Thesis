# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.560 [0.528, 0.592] | 0.566 [0.525, 0.607] | 0.555 [0.508, 0.602] | 0.548 [0.516, 0.580] | 0.556 [0.525, 0.586] |
| small ResNet + ECA, mean pool | 0.580 [0.552, 0.604] | 0.574 [0.533, 0.607] | 0.586 [0.539, 0.625] | 0.569 [0.538, 0.597] | 0.571 [0.541, 0.598] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69 | 53 | 57 | 71 |
| small ResNet + ECA, mean pool | 70 | 52 | 53 | 75 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.656 [0.608, 0.700] | 0.477 [0.398, 0.557] | 0.753 [0.698, 0.809] | 0.512 [0.440, 0.583] | 0.494 [0.420, 0.560] |
| small ResNet + ECA, mean pool | 0.604 [0.556, 0.652] | 0.432 [0.341, 0.523] | 0.698 [0.642, 0.753] | 0.437 [0.368, 0.505] | 0.434 [0.355, 0.506] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 42 | 46 | 40 | 122 |
| small ResNet + ECA, mean pool | 38 | 50 | 49 | 113 |
