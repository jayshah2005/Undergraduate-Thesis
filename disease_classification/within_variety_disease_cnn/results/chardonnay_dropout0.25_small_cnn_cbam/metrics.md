# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.560 [0.528, 0.592] | 0.541 [0.492, 0.590] | 0.578 [0.531, 0.625] | 0.550 [0.516, 0.587] | 0.545 [0.506, 0.582] |
| CNN + CBAM, mean pool | 0.544 [0.512, 0.576] | 0.541 [0.492, 0.582] | 0.547 [0.500, 0.594] | 0.532 [0.500, 0.565] | 0.537 [0.496, 0.571] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 66 | 56 | 54 | 74 |
| CNN + CBAM, mean pool | 66 | 56 | 58 | 70 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.604 [0.560, 0.648] | 0.545 [0.466, 0.625] | 0.636 [0.574, 0.698] | 0.449 [0.396, 0.500] | 0.492 [0.432, 0.545] |
| CNN + CBAM, mean pool | 0.524 [0.476, 0.576] | 0.511 [0.432, 0.591] | 0.531 [0.463, 0.599] | 0.372 [0.323, 0.421] | 0.431 [0.371, 0.485] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48 | 40 | 59 | 103 |
| CNN + CBAM, mean pool | 45 | 43 | 76 | 86 |
