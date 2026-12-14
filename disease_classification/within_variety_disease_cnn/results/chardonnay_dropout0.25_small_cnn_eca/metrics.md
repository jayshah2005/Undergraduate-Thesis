# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.584 [0.552, 0.620] | 0.615 [0.574, 0.656] | 0.555 [0.508, 0.609] | 0.568 [0.536, 0.603] | 0.591 [0.556, 0.624] |
| CNN + ECA, mean pool | 0.564 [0.536, 0.592] | 0.557 [0.516, 0.598] | 0.570 [0.523, 0.609] | 0.553 [0.523, 0.584] | 0.555 [0.525, 0.587] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 75 | 47 | 57 | 71 |
| CNN + ECA, mean pool | 68 | 54 | 55 | 73 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.644 [0.596, 0.688] | 0.477 [0.386, 0.557] | 0.735 [0.679, 0.790] | 0.494 [0.427, 0.564] | 0.486 [0.412, 0.551] |
| CNN + ECA, mean pool | 0.576 [0.524, 0.628] | 0.557 [0.477, 0.636] | 0.586 [0.519, 0.654] | 0.422 [0.370, 0.477] | 0.480 [0.420, 0.536] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 42 | 46 | 43 | 119 |
| CNN + ECA, mean pool | 49 | 39 | 67 | 95 |
