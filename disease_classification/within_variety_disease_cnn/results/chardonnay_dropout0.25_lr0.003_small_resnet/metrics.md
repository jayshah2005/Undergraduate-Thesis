# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.532 [0.512, 0.552] | 0.664 [0.648, 0.689] | 0.406 [0.375, 0.438] | 0.516 [0.500, 0.532] | 0.581 [0.566, 0.598] |
| small ResNet, mean pool | 0.540 [0.512, 0.568] | 0.607 [0.574, 0.631] | 0.477 [0.430, 0.523] | 0.525 [0.500, 0.552] | 0.563 [0.538, 0.586] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 81 | 41 | 76 | 52 |
| small ResNet, mean pool | 74 | 48 | 67 | 61 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.560 [0.516, 0.608] | 0.523 [0.432, 0.602] | 0.580 [0.531, 0.630] | 0.404 [0.352, 0.454] | 0.455 [0.390, 0.514] |
| small ResNet, mean pool | 0.648 [0.604, 0.696] | 0.420 [0.330, 0.511] | 0.772 [0.722, 0.827] | 0.500 [0.421, 0.581] | 0.457 [0.373, 0.532] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 46 | 42 | 68 | 94 |
| small ResNet, mean pool | 37 | 51 | 37 | 125 |
