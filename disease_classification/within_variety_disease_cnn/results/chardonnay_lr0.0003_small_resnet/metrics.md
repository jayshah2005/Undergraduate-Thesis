# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.548 [0.516, 0.580] | 0.492 [0.459, 0.525] | 0.602 [0.547, 0.656] | 0.541 [0.504, 0.579] | 0.515 [0.485, 0.547] |
| small ResNet, mean pool | 0.564 [0.532, 0.596] | 0.615 [0.582, 0.639] | 0.516 [0.461, 0.570] | 0.547 [0.518, 0.579] | 0.579 [0.551, 0.604] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 60 | 62 | 51 | 77 |
| small ResNet, mean pool | 75 | 47 | 62 | 66 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.600 [0.548, 0.652] | 0.364 [0.273, 0.455] | 0.728 [0.673, 0.790] | 0.421 [0.333, 0.506] | 0.390 [0.305, 0.469] |
| small ResNet, mean pool | 0.616 [0.568, 0.664] | 0.409 [0.318, 0.500] | 0.728 [0.673, 0.784] | 0.450 [0.372, 0.527] | 0.429 [0.342, 0.508] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 32 | 56 | 44 | 118 |
| small ResNet, mean pool | 36 | 52 | 44 | 118 |
