# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.569 [0.540, 0.597] | 0.617 [0.570, 0.664] | 0.532 [0.496, 0.567] | 0.500 [0.473, 0.527] | 0.552 [0.519, 0.584] |
| small ResNet + CBAM, mean pool | 0.585 [0.565, 0.605] | 0.523 [0.486, 0.570] | 0.631 [0.610, 0.645] | 0.519 [0.495, 0.541] | 0.521 [0.493, 0.552] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66 | 41 | 66 | 75 |
| small ResNet + CBAM, mean pool | 56 | 51 | 52 | 89 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.536 [0.496, 0.577] | 0.444 [0.385, 0.504] | 0.646 [0.593, 0.699] | 0.600 [0.549, 0.648] | 0.511 [0.458, 0.563] |
| small ResNet + CBAM, mean pool | 0.484 [0.440, 0.532] | 0.452 [0.393, 0.519] | 0.522 [0.451, 0.593] | 0.530 [0.481, 0.581] | 0.488 [0.433, 0.543] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 60 | 75 | 40 | 73 |
| small ResNet + CBAM, mean pool | 61 | 74 | 54 | 59 |
