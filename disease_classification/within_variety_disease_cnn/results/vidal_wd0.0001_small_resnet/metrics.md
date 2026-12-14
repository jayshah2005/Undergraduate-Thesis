# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.324 [0.288, 0.360] | 0.538 [0.423, 0.654] | 0.299 [0.263, 0.335] | 0.082 [0.064, 0.099] | 0.142 [0.111, 0.172] |
| small ResNet, mean pool | 0.384 [0.340, 0.428] | 0.500 [0.385, 0.615] | 0.371 [0.326, 0.415] | 0.084 [0.063, 0.106] | 0.144 [0.108, 0.181] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 14 | 12 | 157 | 67 |
| small ResNet, mean pool | 13 | 13 | 141 | 83 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.532 [0.484, 0.580] | 0.549 [0.491, 0.607] | 0.494 [0.416, 0.558] | 0.709 [0.672, 0.744] | 0.619 [0.571, 0.662] |
| small ResNet, mean pool | 0.520 [0.472, 0.568] | 0.503 [0.445, 0.561] | 0.558 [0.481, 0.636] | 0.719 [0.672, 0.763] | 0.592 [0.538, 0.641] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 95 | 78 | 39 | 38 |
| small ResNet, mean pool | 87 | 86 | 34 | 43 |
