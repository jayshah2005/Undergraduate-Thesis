# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.556 [0.536, 0.576] | 0.648 [0.648, 0.648] | 0.469 [0.430, 0.508] | 0.537 [0.520, 0.556] | 0.587 [0.577, 0.598] |
| CNN + ECA, mean pool | 0.544 [0.524, 0.564] | 0.639 [0.615, 0.648] | 0.453 [0.414, 0.492] | 0.527 [0.510, 0.545] | 0.578 [0.562, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 79 | 43 | 68 | 60 |
| CNN + ECA, mean pool | 78 | 44 | 70 | 58 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.604 [0.556, 0.648] | 0.330 [0.250, 0.409] | 0.753 [0.698, 0.815] | 0.420 [0.338, 0.500] | 0.369 [0.288, 0.443] |
| CNN + ECA, mean pool | 0.500 [0.452, 0.548] | 0.477 [0.386, 0.557] | 0.512 [0.457, 0.574] | 0.347 [0.295, 0.395] | 0.402 [0.338, 0.459] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 29 | 59 | 40 | 122 |
| CNN + ECA, mean pool | 42 | 46 | 79 | 83 |
