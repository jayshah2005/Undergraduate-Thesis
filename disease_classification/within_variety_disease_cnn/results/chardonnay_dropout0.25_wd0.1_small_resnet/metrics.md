# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.536 [0.504, 0.568] | 0.623 [0.582, 0.664] | 0.453 [0.406, 0.508] | 0.521 [0.493, 0.550] | 0.567 [0.538, 0.596] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 76 | 46 | 70 | 58 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.552 [0.508, 0.596] | 0.432 [0.341, 0.511] | 0.617 [0.568, 0.667] | 0.380 [0.321, 0.434] | 0.404 [0.335, 0.466] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 38 | 50 | 62 | 100 |
