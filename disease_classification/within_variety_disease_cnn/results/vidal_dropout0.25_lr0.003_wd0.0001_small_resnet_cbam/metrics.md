# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.412 [0.364, 0.456] | 0.500 [0.385, 0.615] | 0.402 [0.353, 0.451] | 0.088 [0.066, 0.109] | 0.150 [0.112, 0.185] |
| small ResNet + CBAM, mean pool | 0.356 [0.316, 0.396] | 0.423 [0.308, 0.538] | 0.348 [0.308, 0.388] | 0.070 [0.051, 0.089] | 0.120 [0.087, 0.152] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 13 | 13 | 134 | 90 |
| small ResNet + CBAM, mean pool | 11 | 15 | 146 | 78 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.500 [0.460, 0.540] | 0.491 [0.445, 0.543] | 0.519 [0.442, 0.597] | 0.697 [0.656, 0.737] | 0.576 [0.533, 0.618] |
| small ResNet + CBAM, mean pool | 0.496 [0.456, 0.536] | 0.486 [0.434, 0.538] | 0.519 [0.455, 0.584] | 0.694 [0.656, 0.730] | 0.571 [0.527, 0.612] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 85 | 88 | 37 | 40 |
| small ResNet + CBAM, mean pool | 84 | 89 | 37 | 40 |
