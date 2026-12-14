# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.520 [0.492, 0.548] | 0.495 [0.467, 0.523] | 0.539 [0.496, 0.582] | 0.449 [0.423, 0.478] | 0.471 [0.449, 0.495] |
| small ResNet + CBAM, mean pool | 0.476 [0.435, 0.520] | 0.533 [0.467, 0.598] | 0.433 [0.376, 0.489] | 0.416 [0.378, 0.457] | 0.467 [0.421, 0.515] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 53 | 54 | 65 | 76 |
| small ResNet + CBAM, mean pool | 57 | 50 | 80 | 61 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.484 [0.443, 0.532] | 0.319 [0.266, 0.378] | 0.681 [0.619, 0.752] | 0.544 [0.478, 0.618] | 0.402 [0.343, 0.464] |
| small ResNet + CBAM, mean pool | 0.476 [0.431, 0.520] | 0.244 [0.193, 0.304] | 0.752 [0.690, 0.814] | 0.541 [0.452, 0.633] | 0.337 [0.271, 0.404] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 43 | 92 | 36 | 77 |
| small ResNet + CBAM, mean pool | 33 | 102 | 28 | 85 |
