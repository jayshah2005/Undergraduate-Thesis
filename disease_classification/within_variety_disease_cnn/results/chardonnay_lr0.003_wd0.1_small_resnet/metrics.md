# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.536 [0.516, 0.552] | 0.639 [0.623, 0.648] | 0.438 [0.406, 0.469] | 0.520 [0.503, 0.534] | 0.574 [0.560, 0.585] |
| small ResNet, mean pool | 0.572 [0.544, 0.604] | 0.615 [0.582, 0.639] | 0.531 [0.484, 0.586] | 0.556 [0.529, 0.586] | 0.584 [0.559, 0.607] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 78 | 44 | 72 | 56 |
| small ResNet, mean pool | 75 | 47 | 60 | 68 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.608 [0.560, 0.656] | 0.511 [0.420, 0.591] | 0.660 [0.605, 0.722] | 0.450 [0.391, 0.510] | 0.479 [0.411, 0.543] |
| small ResNet, mean pool | 0.656 [0.608, 0.704] | 0.386 [0.295, 0.477] | 0.802 [0.747, 0.852] | 0.515 [0.424, 0.609] | 0.442 [0.353, 0.523] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 45 | 43 | 55 | 107 |
| small ResNet, mean pool | 34 | 54 | 32 | 130 |
