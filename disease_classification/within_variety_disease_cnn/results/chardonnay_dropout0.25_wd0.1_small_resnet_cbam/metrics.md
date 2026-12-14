# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.552 [0.520, 0.584] | 0.541 [0.500, 0.582] | 0.562 [0.516, 0.609] | 0.541 [0.508, 0.575] | 0.541 [0.506, 0.574] |
| small ResNet + CBAM, mean pool | 0.580 [0.548, 0.608] | 0.598 [0.557, 0.631] | 0.562 [0.516, 0.609] | 0.566 [0.535, 0.597] | 0.582 [0.551, 0.610] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66 | 56 | 56 | 72 |
| small ResNet + CBAM, mean pool | 73 | 49 | 56 | 72 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.604 [0.552, 0.652] | 0.466 [0.375, 0.557] | 0.679 [0.617, 0.741] | 0.441 [0.370, 0.507] | 0.453 [0.374, 0.523] |
| small ResNet + CBAM, mean pool | 0.572 [0.520, 0.620] | 0.398 [0.307, 0.478] | 0.667 [0.605, 0.728] | 0.393 [0.325, 0.457] | 0.395 [0.319, 0.462] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 41 | 47 | 52 | 110 |
| small ResNet + CBAM, mean pool | 35 | 53 | 54 | 108 |
