# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.580 [0.552, 0.608] | 0.574 [0.541, 0.607] | 0.586 [0.539, 0.633] | 0.569 [0.539, 0.598] | 0.571 [0.541, 0.600] |
| small ResNet + ECA, mean pool | 0.552 [0.520, 0.584] | 0.607 [0.566, 0.648] | 0.500 [0.445, 0.555] | 0.536 [0.507, 0.568] | 0.569 [0.539, 0.598] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 70 | 52 | 53 | 75 |
| small ResNet + ECA, mean pool | 74 | 48 | 64 | 64 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.596 [0.544, 0.648] | 0.466 [0.375, 0.545] | 0.667 [0.605, 0.728] | 0.432 [0.366, 0.500] | 0.448 [0.374, 0.513] |
| small ResNet + ECA, mean pool | 0.580 [0.532, 0.628] | 0.523 [0.443, 0.602] | 0.611 [0.549, 0.673] | 0.422 [0.368, 0.476] | 0.467 [0.406, 0.526] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 41 | 47 | 54 | 108 |
| small ResNet + ECA, mean pool | 46 | 42 | 63 | 99 |
