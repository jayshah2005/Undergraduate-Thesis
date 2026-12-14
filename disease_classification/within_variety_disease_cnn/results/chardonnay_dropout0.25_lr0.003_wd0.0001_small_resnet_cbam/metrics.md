# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.540 [0.512, 0.568] | 0.615 [0.582, 0.639] | 0.469 [0.422, 0.516] | 0.524 [0.500, 0.550] | 0.566 [0.542, 0.588] |
| small ResNet + CBAM, mean pool | 0.536 [0.516, 0.556] | 0.639 [0.623, 0.648] | 0.438 [0.398, 0.477] | 0.520 [0.503, 0.538] | 0.574 [0.558, 0.587] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 75 | 47 | 68 | 60 |
| small ResNet + CBAM, mean pool | 78 | 44 | 72 | 56 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.576 [0.524, 0.624] | 0.477 [0.386, 0.557] | 0.630 [0.568, 0.691] | 0.412 [0.352, 0.471] | 0.442 [0.373, 0.503] |
| small ResNet + CBAM, mean pool | 0.636 [0.584, 0.684] | 0.420 [0.330, 0.511] | 0.753 [0.691, 0.815] | 0.481 [0.400, 0.562] | 0.448 [0.364, 0.523] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 42 | 46 | 60 | 102 |
| small ResNet + CBAM, mean pool | 37 | 51 | 40 | 122 |
