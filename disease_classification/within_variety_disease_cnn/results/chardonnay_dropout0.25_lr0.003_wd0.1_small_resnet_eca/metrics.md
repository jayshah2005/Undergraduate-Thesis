# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.544 [0.512, 0.576] | 0.590 [0.549, 0.623] | 0.500 [0.445, 0.555] | 0.529 [0.500, 0.562] | 0.558 [0.527, 0.587] |
| small ResNet + ECA, mean pool | 0.572 [0.548, 0.596] | 0.623 [0.598, 0.648] | 0.523 [0.477, 0.570] | 0.555 [0.531, 0.580] | 0.587 [0.565, 0.607] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 72 | 50 | 64 | 64 |
| small ResNet + ECA, mean pool | 76 | 46 | 61 | 67 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.628 [0.580, 0.672] | 0.443 [0.352, 0.523] | 0.728 [0.673, 0.784] | 0.470 [0.400, 0.540] | 0.456 [0.380, 0.523] |
| small ResNet + ECA, mean pool | 0.620 [0.572, 0.668] | 0.455 [0.364, 0.545] | 0.710 [0.654, 0.765] | 0.460 [0.391, 0.528] | 0.457 [0.379, 0.527] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 39 | 49 | 44 | 118 |
| small ResNet + ECA, mean pool | 40 | 48 | 47 | 115 |
