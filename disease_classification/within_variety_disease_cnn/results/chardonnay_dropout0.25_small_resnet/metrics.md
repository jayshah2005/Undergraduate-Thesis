# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.580 [0.544, 0.612] | 0.533 [0.484, 0.574] | 0.625 [0.578, 0.672] | 0.575 [0.536, 0.614] | 0.553 [0.514, 0.588] |
| small ResNet, mean pool | 0.544 [0.516, 0.572] | 0.615 [0.582, 0.639] | 0.477 [0.430, 0.523] | 0.528 [0.503, 0.555] | 0.568 [0.544, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 65 | 57 | 48 | 80 |
| small ResNet, mean pool | 75 | 47 | 67 | 61 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.576 [0.524, 0.624] | 0.511 [0.420, 0.591] | 0.611 [0.549, 0.673] | 0.417 [0.358, 0.469] | 0.459 [0.394, 0.519] |
| small ResNet, mean pool | 0.620 [0.572, 0.664] | 0.534 [0.455, 0.614] | 0.667 [0.611, 0.722] | 0.465 [0.408, 0.522] | 0.497 [0.436, 0.556] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 45 | 43 | 63 | 99 |
| small ResNet, mean pool | 47 | 41 | 54 | 108 |
