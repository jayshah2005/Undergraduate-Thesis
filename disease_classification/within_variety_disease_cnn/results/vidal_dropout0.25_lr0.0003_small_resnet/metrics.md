# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.276 [0.252, 0.304] | 0.615 [0.538, 0.692] | 0.237 [0.210, 0.263] | 0.086 [0.074, 0.096] | 0.150 [0.130, 0.169] |
| small ResNet, mean pool | 0.388 [0.360, 0.416] | 0.577 [0.462, 0.692] | 0.366 [0.339, 0.397] | 0.096 [0.079, 0.114] | 0.164 [0.136, 0.196] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 16 | 10 | 171 | 53 |
| small ResNet, mean pool | 15 | 11 | 142 | 82 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.504 [0.460, 0.548] | 0.514 [0.462, 0.566] | 0.481 [0.390, 0.571] | 0.690 [0.647, 0.736] | 0.589 [0.545, 0.632] |
| small ResNet, mean pool | 0.524 [0.480, 0.564] | 0.514 [0.462, 0.566] | 0.545 [0.480, 0.623] | 0.718 [0.680, 0.756] | 0.599 [0.554, 0.642] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 89 | 84 | 40 | 37 |
| small ResNet, mean pool | 89 | 84 | 35 | 42 |
