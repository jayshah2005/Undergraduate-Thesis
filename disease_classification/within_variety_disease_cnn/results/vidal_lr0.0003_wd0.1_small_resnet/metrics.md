# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.328 [0.292, 0.364] | 0.615 [0.500, 0.731] | 0.295 [0.259, 0.335] | 0.092 [0.076, 0.109] | 0.160 [0.132, 0.189] |
| small ResNet, mean pool | 0.476 [0.444, 0.508] | 0.269 [0.192, 0.346] | 0.500 [0.464, 0.536] | 0.059 [0.042, 0.079] | 0.097 [0.068, 0.129] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 16 | 10 | 158 | 66 |
| small ResNet, mean pool | 7 | 19 | 112 | 112 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.488 [0.444, 0.528] | 0.474 [0.422, 0.520] | 0.519 [0.442, 0.597] | 0.689 [0.647, 0.731] | 0.562 [0.516, 0.605] |
| small ResNet, mean pool | 0.508 [0.464, 0.548] | 0.497 [0.445, 0.549] | 0.532 [0.442, 0.610] | 0.705 [0.661, 0.746] | 0.583 [0.538, 0.625] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 82 | 91 | 37 | 40 |
| small ResNet, mean pool | 86 | 87 | 36 | 41 |
