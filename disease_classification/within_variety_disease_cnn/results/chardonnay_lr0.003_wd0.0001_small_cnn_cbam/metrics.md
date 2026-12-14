# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.568 [0.544, 0.592] | 0.516 [0.484, 0.557] | 0.617 [0.578, 0.648] | 0.562 [0.534, 0.591] | 0.538 [0.513, 0.568] |
| CNN + CBAM, mean pool | 0.532 [0.516, 0.548] | 0.648 [0.648, 0.648] | 0.422 [0.391, 0.453] | 0.516 [0.503, 0.530] | 0.575 [0.566, 0.583] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 63 | 59 | 49 | 79 |
| CNN + CBAM, mean pool | 79 | 43 | 74 | 54 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.636 [0.592, 0.680] | 0.455 [0.375, 0.534] | 0.735 [0.679, 0.790] | 0.482 [0.415, 0.554] | 0.468 [0.395, 0.537] |
| CNN + CBAM, mean pool | 0.596 [0.540, 0.652] | 0.455 [0.364, 0.545] | 0.673 [0.605, 0.741] | 0.430 [0.362, 0.505] | 0.442 [0.367, 0.516] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 40 | 48 | 43 | 119 |
| CNN + CBAM, mean pool | 40 | 48 | 53 | 109 |
