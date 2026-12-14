# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.577 [0.544, 0.613] | 0.598 [0.551, 0.645] | 0.560 [0.511, 0.610] | 0.508 [0.476, 0.545] | 0.549 [0.513, 0.586] |
| small ResNet + CBAM, mean pool | 0.573 [0.569, 0.581] | 0.467 [0.467, 0.467] | 0.652 [0.645, 0.667] | 0.505 [0.500, 0.515] | 0.485 [0.483, 0.490] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 64 | 43 | 62 | 79 |
| small ResNet + CBAM, mean pool | 50 | 57 | 49 | 92 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.500 [0.456, 0.544] | 0.437 [0.378, 0.496] | 0.575 [0.504, 0.646] | 0.551 [0.500, 0.604] | 0.488 [0.433, 0.542] |
| small ResNet + CBAM, mean pool | 0.512 [0.460, 0.565] | 0.363 [0.296, 0.430] | 0.690 [0.619, 0.770] | 0.583 [0.506, 0.663] | 0.447 [0.379, 0.516] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 59 | 76 | 48 | 65 |
| small ResNet + CBAM, mean pool | 49 | 86 | 35 | 78 |
