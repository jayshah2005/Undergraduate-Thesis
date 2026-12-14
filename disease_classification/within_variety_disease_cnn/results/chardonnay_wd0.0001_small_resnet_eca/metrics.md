# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.524 [0.496, 0.552] | 0.607 [0.574, 0.639] | 0.445 [0.406, 0.485] | 0.510 [0.487, 0.534] | 0.554 [0.529, 0.578] |
| small ResNet + ECA, mean pool | 0.536 [0.500, 0.572] | 0.598 [0.549, 0.639] | 0.477 [0.422, 0.539] | 0.521 [0.490, 0.556] | 0.557 [0.524, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 74 | 48 | 71 | 57 |
| small ResNet + ECA, mean pool | 73 | 49 | 67 | 61 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.636 [0.584, 0.680] | 0.477 [0.386, 0.568] | 0.722 [0.667, 0.778] | 0.483 [0.411, 0.550] | 0.480 [0.400, 0.550] |
| small ResNet + ECA, mean pool | 0.620 [0.576, 0.668] | 0.455 [0.364, 0.545] | 0.710 [0.654, 0.765] | 0.460 [0.394, 0.528] | 0.457 [0.383, 0.525] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 42 | 46 | 45 | 117 |
| small ResNet + ECA, mean pool | 40 | 48 | 47 | 115 |
