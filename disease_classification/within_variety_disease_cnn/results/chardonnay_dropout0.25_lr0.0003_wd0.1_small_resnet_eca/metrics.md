# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.548 [0.516, 0.580] | 0.574 [0.525, 0.615] | 0.523 [0.477, 0.578] | 0.534 [0.504, 0.568] | 0.553 [0.517, 0.588] |
| small ResNet + ECA, mean pool | 0.556 [0.528, 0.584] | 0.582 [0.549, 0.615] | 0.531 [0.484, 0.570] | 0.542 [0.515, 0.569] | 0.561 [0.534, 0.587] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 70 | 52 | 61 | 67 |
| small ResNet + ECA, mean pool | 71 | 51 | 60 | 68 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.628 [0.580, 0.672] | 0.466 [0.375, 0.557] | 0.716 [0.660, 0.772] | 0.471 [0.405, 0.537] | 0.469 [0.395, 0.535] |
| small ResNet + ECA, mean pool | 0.608 [0.556, 0.660] | 0.455 [0.364, 0.545] | 0.691 [0.630, 0.753] | 0.444 [0.374, 0.516] | 0.449 [0.376, 0.517] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 41 | 47 | 46 | 116 |
| small ResNet + ECA, mean pool | 40 | 48 | 50 | 112 |
