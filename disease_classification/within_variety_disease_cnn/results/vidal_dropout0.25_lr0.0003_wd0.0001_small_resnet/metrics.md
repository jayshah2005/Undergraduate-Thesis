# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.348 [0.316, 0.384] | 0.538 [0.462, 0.654] | 0.326 [0.290, 0.366] | 0.085 [0.073, 0.100] | 0.147 [0.126, 0.173] |
| small ResNet, mean pool | 0.432 [0.396, 0.468] | 0.500 [0.462, 0.577] | 0.424 [0.384, 0.464] | 0.092 [0.082, 0.106] | 0.155 [0.139, 0.179] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 14 | 12 | 151 | 73 |
| small ResNet, mean pool | 13 | 13 | 129 | 95 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.496 [0.452, 0.540] | 0.474 [0.422, 0.526] | 0.545 [0.455, 0.636] | 0.701 [0.654, 0.750] | 0.566 [0.518, 0.611] |
| small ResNet, mean pool | 0.508 [0.468, 0.548] | 0.497 [0.451, 0.543] | 0.532 [0.467, 0.610] | 0.705 [0.667, 0.743] | 0.583 [0.541, 0.623] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 82 | 91 | 35 | 42 |
| small ResNet, mean pool | 86 | 87 | 36 | 41 |
