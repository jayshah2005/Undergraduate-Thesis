# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.576 [0.548, 0.604] | 0.590 [0.549, 0.623] | 0.562 [0.516, 0.609] | 0.562 [0.534, 0.592] | 0.576 [0.548, 0.602] |
| small ResNet + ECA, mean pool | 0.592 [0.556, 0.624] | 0.598 [0.557, 0.631] | 0.586 [0.531, 0.641] | 0.579 [0.544, 0.617] | 0.589 [0.556, 0.618] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 72 | 50 | 56 | 72 |
| small ResNet + ECA, mean pool | 73 | 49 | 53 | 75 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.584 [0.532, 0.636] | 0.455 [0.364, 0.545] | 0.654 [0.593, 0.716] | 0.417 [0.351, 0.483] | 0.435 [0.361, 0.500] |
| small ResNet + ECA, mean pool | 0.572 [0.520, 0.620] | 0.523 [0.443, 0.602] | 0.599 [0.537, 0.660] | 0.414 [0.361, 0.467] | 0.462 [0.402, 0.520] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 40 | 48 | 56 | 106 |
| small ResNet + ECA, mean pool | 46 | 42 | 65 | 97 |
