# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.568 [0.536, 0.600] | 0.590 [0.549, 0.631] | 0.547 [0.500, 0.594] | 0.554 [0.523, 0.585] | 0.571 [0.537, 0.604] |
| CNN + ECA, mean pool | 0.540 [0.516, 0.564] | 0.631 [0.598, 0.664] | 0.453 [0.414, 0.492] | 0.524 [0.503, 0.545] | 0.572 [0.550, 0.595] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 72 | 50 | 58 | 70 |
| CNN + ECA, mean pool | 77 | 45 | 70 | 58 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.552 [0.500, 0.600] | 0.568 [0.489, 0.648] | 0.543 [0.481, 0.605] | 0.403 [0.357, 0.451] | 0.472 [0.415, 0.524] |
| CNN + ECA, mean pool | 0.616 [0.568, 0.664] | 0.477 [0.386, 0.557] | 0.691 [0.636, 0.747] | 0.457 [0.393, 0.520] | 0.467 [0.395, 0.530] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 50 | 38 | 74 | 88 |
| CNN + ECA, mean pool | 42 | 46 | 50 | 112 |
