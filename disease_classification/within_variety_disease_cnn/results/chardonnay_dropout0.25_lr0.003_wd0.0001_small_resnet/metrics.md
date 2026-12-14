# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.560 [0.536, 0.584] | 0.631 [0.607, 0.648] | 0.492 [0.453, 0.539] | 0.542 [0.521, 0.566] | 0.583 [0.564, 0.601] |
| small ResNet, mean pool | 0.524 [0.488, 0.556] | 0.598 [0.557, 0.631] | 0.453 [0.398, 0.508] | 0.510 [0.480, 0.540] | 0.551 [0.520, 0.578] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 77 | 45 | 65 | 63 |
| small ResNet, mean pool | 73 | 49 | 70 | 58 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.576 [0.528, 0.620] | 0.568 [0.477, 0.648] | 0.580 [0.525, 0.636] | 0.424 [0.376, 0.471] | 0.485 [0.426, 0.543] |
| small ResNet, mean pool | 0.572 [0.520, 0.624] | 0.489 [0.398, 0.568] | 0.617 [0.556, 0.679] | 0.410 [0.350, 0.468] | 0.446 [0.378, 0.510] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 50 | 38 | 68 | 94 |
| small ResNet, mean pool | 43 | 45 | 62 | 100 |
