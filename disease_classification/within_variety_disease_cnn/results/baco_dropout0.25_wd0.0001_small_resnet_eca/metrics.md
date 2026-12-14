# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.593 [0.565, 0.621] | 0.589 [0.542, 0.636] | 0.596 [0.560, 0.624] | 0.525 [0.496, 0.553] | 0.555 [0.520, 0.590] |
| small ResNet + ECA, mean pool | 0.565 [0.552, 0.577] | 0.477 [0.467, 0.495] | 0.631 [0.610, 0.645] | 0.495 [0.481, 0.510] | 0.486 [0.474, 0.502] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 63 | 44 | 57 | 84 |
| small ResNet + ECA, mean pool | 51 | 56 | 52 | 89 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.468 [0.419, 0.516] | 0.363 [0.296, 0.430] | 0.593 [0.513, 0.664] | 0.516 [0.452, 0.578] | 0.426 [0.361, 0.487] |
| small ResNet + ECA, mean pool | 0.508 [0.464, 0.552] | 0.548 [0.481, 0.615] | 0.460 [0.398, 0.522] | 0.548 [0.507, 0.589] | 0.548 [0.498, 0.596] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 49 | 86 | 46 | 67 |
| small ResNet + ECA, mean pool | 74 | 61 | 61 | 52 |
