# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.556 [0.524, 0.588] | 0.549 [0.500, 0.598] | 0.562 [0.508, 0.609] | 0.545 [0.512, 0.579] | 0.547 [0.510, 0.582] |
| small ResNet + CBAM, mean pool | 0.552 [0.520, 0.584] | 0.582 [0.541, 0.623] | 0.523 [0.469, 0.578] | 0.538 [0.507, 0.570] | 0.559 [0.526, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 67 | 55 | 56 | 72 |
| small ResNet + CBAM, mean pool | 71 | 51 | 61 | 67 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.544 [0.496, 0.588] | 0.545 [0.477, 0.614] | 0.543 [0.487, 0.605] | 0.393 [0.349, 0.436] | 0.457 [0.404, 0.507] |
| small ResNet + CBAM, mean pool | 0.648 [0.604, 0.692] | 0.466 [0.375, 0.557] | 0.747 [0.691, 0.802] | 0.500 [0.432, 0.571] | 0.482 [0.405, 0.552] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 48 | 40 | 74 | 88 |
| small ResNet + CBAM, mean pool | 41 | 47 | 41 | 121 |
