# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.548 [0.524, 0.568] | 0.631 [0.607, 0.648] | 0.469 [0.437, 0.508] | 0.531 [0.510, 0.550] | 0.577 [0.556, 0.592] |
| CNN + ECA, mean pool | 0.564 [0.532, 0.592] | 0.598 [0.557, 0.631] | 0.531 [0.484, 0.578] | 0.549 [0.519, 0.578] | 0.573 [0.543, 0.598] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 77 | 45 | 68 | 60 |
| CNN + ECA, mean pool | 73 | 49 | 60 | 68 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.608 [0.560, 0.652] | 0.330 [0.250, 0.409] | 0.759 [0.704, 0.815] | 0.426 [0.344, 0.507] | 0.372 [0.293, 0.446] |
| CNN + ECA, mean pool | 0.472 [0.424, 0.516] | 0.455 [0.364, 0.534] | 0.481 [0.426, 0.537] | 0.323 [0.274, 0.366] | 0.377 [0.315, 0.432] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 29 | 59 | 39 | 123 |
| CNN + ECA, mean pool | 40 | 48 | 84 | 78 |
