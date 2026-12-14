# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.584 [0.548, 0.620] | 0.434 [0.385, 0.492] | 0.727 [0.680, 0.773] | 0.602 [0.552, 0.652] | 0.505 [0.456, 0.555] |
| small ResNet, mean pool | 0.584 [0.544, 0.628] | 0.508 [0.451, 0.566] | 0.656 [0.594, 0.711] | 0.585 [0.537, 0.636] | 0.544 [0.493, 0.593] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 53 | 69 | 35 | 93 |
| small ResNet, mean pool | 62 | 60 | 44 | 84 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.636 [0.588, 0.684] | 0.455 [0.375, 0.534] | 0.735 [0.673, 0.796] | 0.482 [0.411, 0.558] | 0.468 [0.400, 0.538] |
| small ResNet, mean pool | 0.596 [0.544, 0.648] | 0.545 [0.455, 0.636] | 0.623 [0.562, 0.691] | 0.440 [0.384, 0.500] | 0.487 [0.423, 0.549] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 40 | 48 | 43 | 119 |
| small ResNet, mean pool | 48 | 40 | 61 | 101 |
