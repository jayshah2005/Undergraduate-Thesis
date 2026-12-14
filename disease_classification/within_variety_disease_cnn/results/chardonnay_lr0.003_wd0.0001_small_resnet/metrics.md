# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.560 [0.528, 0.592] | 0.607 [0.566, 0.639] | 0.516 [0.461, 0.570] | 0.544 [0.514, 0.576] | 0.574 [0.545, 0.602] |
| small ResNet, mean pool | 0.536 [0.504, 0.568] | 0.590 [0.549, 0.631] | 0.484 [0.438, 0.531] | 0.522 [0.493, 0.551] | 0.554 [0.525, 0.585] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 74 | 48 | 62 | 66 |
| small ResNet, mean pool | 72 | 50 | 66 | 62 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.556 [0.516, 0.592] | 0.568 [0.489, 0.636] | 0.549 [0.506, 0.593] | 0.407 [0.366, 0.445] | 0.474 [0.423, 0.522] |
| small ResNet, mean pool | 0.560 [0.512, 0.608] | 0.455 [0.364, 0.545] | 0.617 [0.562, 0.673] | 0.392 [0.330, 0.454] | 0.421 [0.349, 0.488] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 50 | 38 | 73 | 89 |
| small ResNet, mean pool | 40 | 48 | 62 | 100 |
