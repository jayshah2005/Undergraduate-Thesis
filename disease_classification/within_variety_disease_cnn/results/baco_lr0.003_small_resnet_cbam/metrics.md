# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.565 [0.536, 0.593] | 0.654 [0.617, 0.692] | 0.496 [0.461, 0.532] | 0.496 [0.472, 0.521] | 0.565 [0.537, 0.592] |
| small ResNet + CBAM, mean pool | 0.597 [0.569, 0.629] | 0.645 [0.598, 0.682] | 0.560 [0.518, 0.603] | 0.527 [0.500, 0.556] | 0.580 [0.549, 0.610] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 70 | 37 | 71 | 70 |
| small ResNet + CBAM, mean pool | 69 | 38 | 62 | 79 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.500 [0.460, 0.544] | 0.430 [0.370, 0.489] | 0.584 [0.513, 0.646] | 0.552 [0.505, 0.604] | 0.483 [0.433, 0.534] |
| small ResNet + CBAM, mean pool | 0.504 [0.452, 0.556] | 0.415 [0.348, 0.482] | 0.611 [0.531, 0.690] | 0.560 [0.496, 0.624] | 0.477 [0.410, 0.540] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 58 | 77 | 47 | 66 |
| small ResNet + CBAM, mean pool | 56 | 79 | 44 | 69 |
