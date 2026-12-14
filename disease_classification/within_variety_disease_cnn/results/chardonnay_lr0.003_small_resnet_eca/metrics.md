# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.584 [0.556, 0.612] | 0.508 [0.467, 0.549] | 0.656 [0.617, 0.695] | 0.585 [0.550, 0.619] | 0.544 [0.507, 0.579] |
| small ResNet + ECA, mean pool | 0.560 [0.524, 0.592] | 0.574 [0.525, 0.615] | 0.547 [0.492, 0.602] | 0.547 [0.512, 0.583] | 0.560 [0.522, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 62 | 60 | 44 | 84 |
| small ResNet + ECA, mean pool | 70 | 52 | 58 | 70 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.572 [0.536, 0.604] | 0.557 [0.489, 0.625] | 0.580 [0.543, 0.617] | 0.419 [0.381, 0.455] | 0.478 [0.429, 0.524] |
| small ResNet + ECA, mean pool | 0.620 [0.576, 0.664] | 0.398 [0.307, 0.489] | 0.741 [0.685, 0.796] | 0.455 [0.380, 0.528] | 0.424 [0.342, 0.500] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 49 | 39 | 68 | 94 |
| small ResNet + ECA, mean pool | 35 | 53 | 42 | 120 |
