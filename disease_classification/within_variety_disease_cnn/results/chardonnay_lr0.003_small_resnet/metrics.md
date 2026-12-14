# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.552 [0.520, 0.584] | 0.590 [0.549, 0.623] | 0.516 [0.461, 0.570] | 0.537 [0.507, 0.569] | 0.562 [0.535, 0.589] |
| small ResNet, mean pool | 0.536 [0.504, 0.572] | 0.598 [0.549, 0.648] | 0.477 [0.430, 0.531] | 0.521 [0.493, 0.553] | 0.557 [0.525, 0.590] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 72 | 50 | 62 | 66 |
| small ResNet, mean pool | 73 | 49 | 67 | 61 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.584 [0.536, 0.628] | 0.500 [0.409, 0.580] | 0.630 [0.574, 0.685] | 0.423 [0.367, 0.477] | 0.458 [0.392, 0.520] |
| small ResNet, mean pool | 0.620 [0.568, 0.668] | 0.409 [0.307, 0.500] | 0.735 [0.679, 0.790] | 0.456 [0.377, 0.536] | 0.431 [0.341, 0.506] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 44 | 44 | 60 | 102 |
| small ResNet, mean pool | 36 | 52 | 43 | 119 |
