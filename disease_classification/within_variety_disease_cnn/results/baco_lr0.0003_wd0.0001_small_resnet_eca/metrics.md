# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.560 [0.524, 0.597] | 0.561 [0.505, 0.617] | 0.560 [0.511, 0.610] | 0.492 [0.455, 0.530] | 0.524 [0.483, 0.564] |
| small ResNet + ECA, mean pool | 0.548 [0.500, 0.597] | 0.598 [0.523, 0.673] | 0.511 [0.454, 0.574] | 0.481 [0.437, 0.526] | 0.533 [0.480, 0.583] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 60 | 47 | 62 | 79 |
| small ResNet + ECA, mean pool | 64 | 43 | 69 | 72 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.472 [0.431, 0.512] | 0.378 [0.326, 0.430] | 0.584 [0.531, 0.646] | 0.520 [0.471, 0.573] | 0.438 [0.388, 0.488] |
| small ResNet + ECA, mean pool | 0.496 [0.456, 0.540] | 0.356 [0.296, 0.415] | 0.664 [0.602, 0.726] | 0.558 [0.500, 0.622] | 0.434 [0.376, 0.491] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 51 | 84 | 47 | 66 |
| small ResNet + ECA, mean pool | 48 | 87 | 38 | 75 |
