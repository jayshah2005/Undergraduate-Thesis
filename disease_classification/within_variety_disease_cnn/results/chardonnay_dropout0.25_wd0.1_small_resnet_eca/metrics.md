# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.560 [0.528, 0.592] | 0.582 [0.541, 0.623] | 0.539 [0.492, 0.586] | 0.546 [0.515, 0.577] | 0.563 [0.531, 0.594] |
| small ResNet + ECA, mean pool | 0.560 [0.528, 0.588] | 0.598 [0.566, 0.631] | 0.523 [0.469, 0.570] | 0.545 [0.514, 0.575] | 0.570 [0.541, 0.595] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 71 | 51 | 59 | 69 |
| small ResNet + ECA, mean pool | 73 | 49 | 61 | 67 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.608 [0.560, 0.656] | 0.455 [0.364, 0.545] | 0.691 [0.636, 0.753] | 0.444 [0.379, 0.512] | 0.449 [0.376, 0.520] |
| small ResNet + ECA, mean pool | 0.500 [0.452, 0.548] | 0.500 [0.420, 0.580] | 0.500 [0.444, 0.562] | 0.352 [0.306, 0.395] | 0.413 [0.354, 0.465] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 40 | 48 | 50 | 112 |
| small ResNet + ECA, mean pool | 44 | 44 | 81 | 81 |
