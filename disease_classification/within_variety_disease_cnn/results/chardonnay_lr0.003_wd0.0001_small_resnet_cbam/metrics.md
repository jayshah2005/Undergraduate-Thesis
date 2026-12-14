# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.564 [0.532, 0.596] | 0.566 [0.525, 0.607] | 0.562 [0.516, 0.609] | 0.552 [0.520, 0.584] | 0.559 [0.525, 0.593] |
| small ResNet + CBAM, mean pool | 0.532 [0.504, 0.560] | 0.615 [0.582, 0.639] | 0.453 [0.406, 0.492] | 0.517 [0.493, 0.542] | 0.562 [0.538, 0.582] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 69 | 53 | 56 | 72 |
| small ResNet + CBAM, mean pool | 75 | 47 | 70 | 58 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.576 [0.528, 0.620] | 0.500 [0.409, 0.580] | 0.617 [0.562, 0.673] | 0.415 [0.358, 0.468] | 0.454 [0.385, 0.515] |
| small ResNet + CBAM, mean pool | 0.640 [0.592, 0.688] | 0.500 [0.409, 0.580] | 0.716 [0.667, 0.772] | 0.489 [0.420, 0.554] | 0.494 [0.420, 0.560] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 44 | 44 | 62 | 100 |
| small ResNet + CBAM, mean pool | 44 | 44 | 46 | 116 |
