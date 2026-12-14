# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.464 [0.416, 0.516] | 0.462 [0.346, 0.539] | 0.464 [0.411, 0.518] | 0.091 [0.072, 0.111] | 0.152 [0.120, 0.184] |
| small ResNet, mean pool | 0.444 [0.400, 0.484] | 0.385 [0.269, 0.538] | 0.451 [0.406, 0.496] | 0.075 [0.053, 0.101] | 0.126 [0.088, 0.169] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 12 | 14 | 120 | 104 |
| small ResNet, mean pool | 10 | 16 | 123 | 101 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.508 [0.460, 0.552] | 0.514 [0.462, 0.566] | 0.494 [0.403, 0.584] | 0.695 [0.652, 0.742] | 0.591 [0.545, 0.634] |
| small ResNet, mean pool | 0.528 [0.484, 0.572] | 0.526 [0.468, 0.584] | 0.532 [0.455, 0.610] | 0.717 [0.675, 0.756] | 0.607 [0.560, 0.652] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 89 | 84 | 39 | 38 |
| small ResNet, mean pool | 91 | 82 | 36 | 41 |
