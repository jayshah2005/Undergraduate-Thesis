# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.520 [0.480, 0.560] | 0.308 [0.231, 0.385] | 0.545 [0.504, 0.589] | 0.073 [0.053, 0.095] | 0.118 [0.086, 0.154] |
| small ResNet, mean pool | 0.544 [0.496, 0.592] | 0.385 [0.231, 0.538] | 0.562 [0.509, 0.612] | 0.093 [0.059, 0.126] | 0.149 [0.094, 0.204] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 8 | 18 | 102 | 122 |
| small ResNet, mean pool | 10 | 16 | 98 | 126 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.488 [0.440, 0.536] | 0.468 [0.405, 0.526] | 0.532 [0.455, 0.610] | 0.692 [0.646, 0.734] | 0.559 [0.504, 0.610] |
| small ResNet, mean pool | 0.516 [0.468, 0.560] | 0.503 [0.445, 0.561] | 0.545 [0.455, 0.636] | 0.713 [0.667, 0.758] | 0.590 [0.540, 0.638] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 81 | 92 | 36 | 41 |
| small ResNet, mean pool | 87 | 86 | 35 | 42 |
