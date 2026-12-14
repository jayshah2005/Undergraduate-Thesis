# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.440 [0.396, 0.488] | 0.423 [0.308, 0.538] | 0.442 [0.393, 0.491] | 0.081 [0.058, 0.105] | 0.136 [0.097, 0.176] |
| small ResNet + ECA, mean pool | 0.504 [0.464, 0.544] | 0.269 [0.154, 0.385] | 0.531 [0.491, 0.571] | 0.062 [0.038, 0.087] | 0.101 [0.061, 0.141] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 11 | 15 | 125 | 99 |
| small ResNet + ECA, mean pool | 7 | 19 | 105 | 119 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.484 [0.440, 0.532] | 0.434 [0.376, 0.491] | 0.597 [0.519, 0.675] | 0.708 [0.660, 0.755] | 0.538 [0.484, 0.588] |
| small ResNet + ECA, mean pool | 0.504 [0.456, 0.548] | 0.480 [0.422, 0.538] | 0.558 [0.481, 0.636] | 0.709 [0.661, 0.752] | 0.572 [0.520, 0.622] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 75 | 98 | 31 | 46 |
| small ResNet + ECA, mean pool | 83 | 90 | 34 | 43 |
