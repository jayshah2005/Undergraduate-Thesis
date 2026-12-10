# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.572 [0.548, 0.596] | 0.500 [0.467, 0.533] | 0.641 [0.602, 0.672] | 0.570 [0.541, 0.596] | 0.533 [0.507, 0.560] |
| small ResNet + ECA, mean pool | 0.536 [0.516, 0.556] | 0.631 [0.607, 0.648] | 0.445 [0.414, 0.484] | 0.520 [0.503, 0.538] | 0.570 [0.553, 0.586] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 61 | 61 | 46 | 82 |
| small ResNet + ECA, mean pool | 77 | 45 | 71 | 57 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.632 [0.588, 0.676] | 0.591 [0.511, 0.659] | 0.654 [0.605, 0.704] | 0.481 [0.435, 0.532] | 0.531 [0.476, 0.580] |
| small ResNet + ECA, mean pool | 0.644 [0.596, 0.688] | 0.432 [0.341, 0.523] | 0.759 [0.704, 0.815] | 0.494 [0.418, 0.567] | 0.461 [0.377, 0.533] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 52 | 36 | 56 | 106 |
| small ResNet + ECA, mean pool | 38 | 50 | 39 | 123 |
