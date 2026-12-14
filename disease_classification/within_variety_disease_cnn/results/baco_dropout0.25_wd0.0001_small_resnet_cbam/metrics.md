# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.552 [0.520, 0.589] | 0.589 [0.542, 0.645] | 0.525 [0.482, 0.567] | 0.485 [0.454, 0.519] | 0.532 [0.496, 0.571] |
| small ResNet + CBAM, mean pool | 0.565 [0.532, 0.597] | 0.654 [0.607, 0.701] | 0.496 [0.454, 0.546] | 0.496 [0.467, 0.526] | 0.565 [0.531, 0.598] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 63 | 44 | 67 | 74 |
| small ResNet + CBAM, mean pool | 70 | 37 | 71 | 70 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.496 [0.464, 0.528] | 0.556 [0.511, 0.607] | 0.425 [0.381, 0.469] | 0.536 [0.507, 0.565] | 0.545 [0.509, 0.582] |
| small ResNet + CBAM, mean pool | 0.456 [0.407, 0.504] | 0.259 [0.200, 0.319] | 0.690 [0.619, 0.761] | 0.500 [0.414, 0.586] | 0.341 [0.269, 0.407] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 75 | 60 | 65 | 48 |
| small ResNet + CBAM, mean pool | 35 | 100 | 35 | 78 |
