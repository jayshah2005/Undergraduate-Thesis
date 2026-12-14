# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.572 [0.544, 0.600] | 0.549 [0.516, 0.582] | 0.594 [0.547, 0.641] | 0.563 [0.532, 0.595] | 0.556 [0.527, 0.584] |
| small ResNet + CBAM, mean pool | 0.568 [0.536, 0.600] | 0.590 [0.549, 0.631] | 0.547 [0.492, 0.602] | 0.554 [0.522, 0.587] | 0.571 [0.542, 0.602] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 67 | 55 | 52 | 76 |
| small ResNet + CBAM, mean pool | 72 | 50 | 58 | 70 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.580 [0.536, 0.628] | 0.409 [0.330, 0.489] | 0.673 [0.617, 0.728] | 0.404 [0.341, 0.469] | 0.407 [0.337, 0.471] |
| small ResNet + CBAM, mean pool | 0.600 [0.552, 0.648] | 0.511 [0.432, 0.591] | 0.648 [0.586, 0.710] | 0.441 [0.382, 0.500] | 0.474 [0.410, 0.535] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 36 | 52 | 53 | 109 |
| small ResNet + CBAM, mean pool | 45 | 43 | 57 | 105 |
