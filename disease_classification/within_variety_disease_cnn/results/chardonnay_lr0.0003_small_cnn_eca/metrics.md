# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.552 [0.532, 0.572] | 0.639 [0.623, 0.648] | 0.469 [0.430, 0.508] | 0.534 [0.517, 0.552] | 0.582 [0.568, 0.596] |
| CNN + ECA, mean pool | 0.560 [0.528, 0.592] | 0.574 [0.533, 0.615] | 0.547 [0.500, 0.594] | 0.547 [0.516, 0.579] | 0.560 [0.528, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 78 | 44 | 68 | 60 |
| CNN + ECA, mean pool | 70 | 52 | 58 | 70 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.596 [0.548, 0.644] | 0.364 [0.273, 0.443] | 0.722 [0.660, 0.778] | 0.416 [0.338, 0.493] | 0.388 [0.307, 0.461] |
| CNN + ECA, mean pool | 0.520 [0.476, 0.564] | 0.511 [0.432, 0.591] | 0.525 [0.475, 0.574] | 0.369 [0.325, 0.413] | 0.429 [0.372, 0.483] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 32 | 56 | 45 | 117 |
| CNN + ECA, mean pool | 45 | 43 | 77 | 85 |
