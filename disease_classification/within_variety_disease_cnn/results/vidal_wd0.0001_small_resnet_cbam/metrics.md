# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.332 [0.300, 0.368] | 0.500 [0.385, 0.615] | 0.312 [0.277, 0.348] | 0.078 [0.062, 0.094] | 0.135 [0.106, 0.162] |
| small ResNet + CBAM, mean pool | 0.388 [0.344, 0.432] | 0.500 [0.346, 0.654] | 0.375 [0.326, 0.420] | 0.085 [0.060, 0.111] | 0.145 [0.103, 0.190] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 13 | 13 | 154 | 70 |
| small ResNet + CBAM, mean pool | 13 | 13 | 140 | 84 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.488 [0.444, 0.532] | 0.445 [0.393, 0.497] | 0.584 [0.506, 0.662] | 0.706 [0.661, 0.750] | 0.546 [0.498, 0.593] |
| small ResNet + CBAM, mean pool | 0.476 [0.432, 0.516] | 0.434 [0.382, 0.486] | 0.571 [0.494, 0.649] | 0.694 [0.648, 0.739] | 0.534 [0.485, 0.580] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 77 | 96 | 32 | 45 |
| small ResNet + CBAM, mean pool | 75 | 98 | 33 | 44 |
