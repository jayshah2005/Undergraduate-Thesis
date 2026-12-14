# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.584 [0.544, 0.624] | 0.549 [0.492, 0.607] | 0.617 [0.555, 0.672] | 0.578 [0.534, 0.621] | 0.563 [0.517, 0.607] |
| small ResNet, mean pool | 0.584 [0.544, 0.624] | 0.492 [0.434, 0.549] | 0.672 [0.617, 0.727] | 0.588 [0.541, 0.636] | 0.536 [0.486, 0.583] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 67 | 55 | 49 | 79 |
| small ResNet, mean pool | 60 | 62 | 42 | 86 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.648 [0.600, 0.700] | 0.523 [0.443, 0.602] | 0.716 [0.654, 0.778] | 0.500 [0.435, 0.573] | 0.511 [0.440, 0.578] |
| small ResNet, mean pool | 0.624 [0.576, 0.676] | 0.636 [0.557, 0.716] | 0.617 [0.556, 0.685] | 0.475 [0.424, 0.530] | 0.544 [0.485, 0.600] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 46 | 42 | 46 | 116 |
| small ResNet, mean pool | 56 | 32 | 62 | 100 |
