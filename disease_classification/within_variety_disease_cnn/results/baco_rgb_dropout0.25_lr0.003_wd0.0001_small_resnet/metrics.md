# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.581 [0.552, 0.609] | 0.598 [0.551, 0.645] | 0.567 [0.532, 0.603] | 0.512 [0.484, 0.542] | 0.552 [0.517, 0.585] |
| small ResNet, mean pool | 0.560 [0.528, 0.589] | 0.561 [0.514, 0.607] | 0.560 [0.518, 0.603] | 0.492 [0.460, 0.522] | 0.524 [0.491, 0.558] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 64 | 43 | 61 | 80 |
| small ResNet, mean pool | 60 | 47 | 62 | 79 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.565 [0.516, 0.617] | 0.474 [0.407, 0.541] | 0.673 [0.602, 0.743] | 0.634 [0.574, 0.701] | 0.542 [0.480, 0.603] |
| small ResNet, mean pool | 0.524 [0.476, 0.577] | 0.430 [0.363, 0.496] | 0.637 [0.558, 0.708] | 0.586 [0.524, 0.649] | 0.496 [0.433, 0.556] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 64 | 71 | 37 | 76 |
| small ResNet, mean pool | 58 | 77 | 41 | 72 |
