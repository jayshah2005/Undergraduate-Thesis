# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.524 [0.484, 0.565] | 0.636 [0.579, 0.701] | 0.440 [0.390, 0.496] | 0.463 [0.430, 0.497] | 0.535 [0.496, 0.577] |
| small ResNet + ECA, mean pool | 0.496 [0.456, 0.532] | 0.654 [0.598, 0.710] | 0.376 [0.319, 0.433] | 0.443 [0.414, 0.473] | 0.528 [0.492, 0.564] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 68 | 39 | 79 | 62 |
| small ResNet + ECA, mean pool | 70 | 37 | 88 | 53 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.472 [0.431, 0.516] | 0.304 [0.244, 0.363] | 0.673 [0.611, 0.735] | 0.526 [0.458, 0.598] | 0.385 [0.322, 0.445] |
| small ResNet + ECA, mean pool | 0.508 [0.460, 0.556] | 0.407 [0.341, 0.474] | 0.628 [0.566, 0.690] | 0.567 [0.506, 0.626] | 0.474 [0.412, 0.533] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 41 | 94 | 37 | 76 |
| small ResNet + ECA, mean pool | 55 | 80 | 42 | 71 |
