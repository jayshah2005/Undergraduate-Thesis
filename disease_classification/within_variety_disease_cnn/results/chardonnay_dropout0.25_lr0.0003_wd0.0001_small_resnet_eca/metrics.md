# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.552 [0.516, 0.588] | 0.574 [0.525, 0.623] | 0.531 [0.477, 0.586] | 0.538 [0.504, 0.574] | 0.556 [0.518, 0.592] |
| small ResNet + ECA, mean pool | 0.552 [0.516, 0.588] | 0.541 [0.492, 0.590] | 0.562 [0.508, 0.617] | 0.541 [0.504, 0.578] | 0.541 [0.504, 0.576] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 70 | 52 | 60 | 68 |
| small ResNet + ECA, mean pool | 66 | 56 | 56 | 72 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.620 [0.572, 0.664] | 0.489 [0.398, 0.568] | 0.691 [0.636, 0.741] | 0.462 [0.400, 0.522] | 0.475 [0.402, 0.538] |
| small ResNet + ECA, mean pool | 0.572 [0.520, 0.624] | 0.455 [0.364, 0.545] | 0.636 [0.568, 0.704] | 0.404 [0.340, 0.468] | 0.428 [0.356, 0.495] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 43 | 45 | 50 | 112 |
| small ResNet + ECA, mean pool | 40 | 48 | 59 | 103 |
