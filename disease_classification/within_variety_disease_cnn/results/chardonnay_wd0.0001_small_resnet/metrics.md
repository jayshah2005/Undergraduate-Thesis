# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.524 [0.500, 0.548] | 0.598 [0.566, 0.631] | 0.453 [0.422, 0.492] | 0.510 [0.490, 0.532] | 0.551 [0.528, 0.575] |
| small ResNet, mean pool | 0.556 [0.528, 0.588] | 0.623 [0.598, 0.648] | 0.492 [0.445, 0.547] | 0.539 [0.514, 0.569] | 0.578 [0.555, 0.600] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 73 | 49 | 70 | 58 |
| small ResNet, mean pool | 76 | 46 | 65 | 63 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.540 [0.492, 0.588] | 0.409 [0.318, 0.500] | 0.611 [0.556, 0.661] | 0.364 [0.299, 0.424] | 0.385 [0.309, 0.453] |
| small ResNet, mean pool | 0.628 [0.580, 0.676] | 0.534 [0.455, 0.614] | 0.679 [0.623, 0.735] | 0.475 [0.416, 0.535] | 0.503 [0.440, 0.562] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 36 | 52 | 63 | 99 |
| small ResNet, mean pool | 47 | 41 | 52 | 110 |
